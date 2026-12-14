import numpy as np
import itertools as it
from multiprocessing import shared_memory


def init_worker(x, y):  # (name, memory address, shape, dtype)
    globals()['shm'] = []


    def connect(x, shm=shm):  # (memory address, shape, dtype)
        shm.append(shared_memory.SharedMemory(name=x[0]))
        # shape, dtype, buffer
        return np.ndarray(x[1], x[2], shm[-1].buf)


    for i in x:
        globals()[i[0]] = connect(i[1:])
    for i in y:
        globals()[i[0]] = []
        for j in i[1]:
            globals()[i[0]].append(connect(j))


def compute(x, y):  # Slot, level
    CDFs[x, y] = np.bincount(
        ((main_sc[smm_vi[x][0], y, None]
          + comb_sc[y][smm_vi[x][1]] - mini) / width)
        .astype(np.int16).ravel(),
        (smm_v[x][:, None] * rv[y]).ravel(), bins
    ).astype(np.float32)
    np.cumsum(CDFs[x, y], out=CDFs[x, y])
    # CDFs[x, y] /= CDFs[x, y, -1]
    print('.', end='', flush=True)


if __name__ == '__main__':
    from scipy.signal import fftconvolve
    import plotly.graph_objects as go
    from concurrent.futures import (ProcessPoolExecutor,
                                    as_completed)

    slot_main = np.array((
        (0, 0, 0, 0, 1, 0,
         0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 0, 1, 0, 0,
         0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 0, 0),
        (4 / 15, 4 / 15, 4 / 15, 0, 0, 0,
         0.1, 0.1, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 0, 0),
        (0.1925, 0.1925, 0.19, 0, 0, 0,
         0, 0.025, 0, 0, 0,
         0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05),
        (0.22, 0.22, 0.22, 0, 0, 0,
         0, 0.04, 0.1, 0.1, 0.1,
         0, 0, 0, 0, 0, 0, 0, 0)
    ), dtype=np.float32)
    print('slot_main')

    minor_wei = np.array((
        4, 4, 4, 6, 6, 6,
        4, 4, 3, 3, 0,
        0, 0, 0, 0, 0, 0, 0, 0
    ), dtype=np.float32)  # Extended rolling weights
    main_minor = np.zeros((19, 210), dtype=np.float32)
    mmi = np.indices((19, 210), dtype=np.uint8)
    combs = np.fromiter(
        it.chain.from_iterable(it.combinations(range(10), 4)),
        dtype=np.int8, count=840
    ).reshape(210, 4)
    perms = np.fromiter(
        it.chain.from_iterable(it.permutations(range(4))),
        dtype=np.int8, count=96
    ).reshape(24, 4)
    mask = (mmi[0, ..., None] != combs[mmi[1]]).all(axis=2)
    main_minor[mask] = (
        minor_wei[combs[mmi[1, mask]]][:, perms]
        / ((minor_wei.sum() - minor_wei)
           [mmi[0, mask], None, None]
           - np.pad(minor_wei[combs[mmi[1, mask]]][:, perms]
                    [..., :-1].cumsum(axis=2),
                    ((0, 0), (0, 0), (1, 0))))
    ).prod(axis=2).sum(axis=1)
    print('main_minor')

    smm = slot_main[:, :, None] * main_minor
    smm_vi = tuple(np.nonzero(i != 0) for i in smm)
    smm_v = tuple(i[j] for i, j in zip(smm, smm_vi))
    smm_vi = [np.array(i, dtype=np.uint8) for i in smm_vi]
    print('smm')

    # Distributions for ratios of 4 minor affixes
    ratios = [np.zeros((11, 11, 11, 11))]
    ratios[0][7:, 7:, 7:, 7:] = 1 / 256
    enhancements = np.zeros((11, 11, 11, 11))
    enhancements[7:, 0, 0, 0] = 1 / 16
    enhancements[0, 7:, 0, 0] = 1 / 16
    enhancements[0, 0, 7:, 0] = 1 / 16
    enhancements[0, 0, 0, 7:] = 1 / 16
    for i in range(5):
        ratios.append(fftconvolve(ratios[i], enhancements))
    ratios = tuple((0.75*np.pad(ratios[i], ((0, 10),)*4)
                    + 0.25*ratios[i+1]).astype(np.float32)
                   for i in range(5))
    rvi = tuple(np.nonzero(i > 1e-10) for i in ratios)
    rv = tuple(i[j] for i, j in zip(ratios, rvi))
    print('ratios')


    # Prepare other data for CDFs
    def directly_process():
        global main_init, main, minor
        main_init *= weights
        main *= weights
        minor *= weights


    def normalize():  # To the highest values of minor affixes
        global main_init, main, minor
        main_init *= weights / minor
        main *= weights / minor
        minor = weights


    main_init = np.array((
        0.149, 0.149, 0.186, 100, 1530, 0,
        0.166, 59.7, 0.099, 0.199, 0.115,
        0.149, 0.149, 0.149, 0.149, 0.149, 0.149, 0.149, 0.186
    ), dtype=np.float32)  # Level 4
    main = np.array((
        0.466, 0.466, 0.583, 311, 4780, 0,
        0.518, 187, 0.311, 0.622, 0.359,
        0.466, 0.466, 0.466, 0.466, 0.466, 0.466, 0.466, 0.583
    ), dtype=np.float32)
    minor = np.array((
        0.0583, 0.0583, 0.0729, 19.45, 298.75, 23.15,
        0.0648, 23.31, 0.0389, 0.0777, 1,
        1, 1, 1, 1, 1, 1, 1, 1
    ), dtype=np.float32)  # Extended
    mini = np.asarray(0, dtype=np.float32)
    maxi = np.asarray(110, dtype=np.float32)
    bins = np.asarray(4096, dtype=np.int16)
    CDFs_x, width = np.linspace(mini, maxi, bins + 1,
                                retstep=True, dtype=np.float32)
    weights = np.array((
        # ATK%, HP%, DEF%, Flat ATK, Flat HP, Flat DEF
        0, 0, 0, 0, 0, 0,
        # Energy Recharge, Mastery, CRIT Rate, CRIT DMG, Healing
        0, 0, 200, 100, 0,
        # Anemo, Geo, Electro, Dendro, Hydro, Pyro, Cyro, Physical
        0, 0, 0, 0, 0, 0, 0, 0
    ), dtype=np.float32)
    directly_process()
    main_sc = (
        main_init[:, None]*np.linspace(1, 0, 5, dtype=np.float32)
        + main[:, None]*np.linspace(0, 1, 5, dtype=np.float32)
    )
    comb_sc = tuple(minor[combs] @ np.array(i, dtype=np.float32)
                    / 10 for i in rvi)  # [(210, len(dvi))]


    # Multiprocessing
    def sm(ita, mlis):  # iterable np.arr, .append([sh_mem])
        mlis.append([])
        for i in ita:
            mlis[-1].append(shared_memory.SharedMemory
                            (create=True, size=i.nbytes))
            mlis[-1][-1].buf[:] = memoryview(i).cast('B')


    data = [('main_sc', 'mini', 'bins', 'width')]
    data.append(tuple(globals()[i] for i in data[0]))
    sm(data[1], data)  # [(''), (arr), [sm]]

    lists = [('comb_sc', 'rv', 'smm_vi', 'smm_v')]
    lists.append(tuple(globals()[i] for i in lists[0]))
    lists.append([])  # [(''), ([arr]), [[sm]]]
    for i in lists[1]:
        sm(i, lists[2])

    # Prepare shared memory of CDFs
    CDFs_shape, CDFs_dtype = (5, 5, int(bins)), np.float32
    smCDFs = shared_memory.SharedMemory(
        create=True,
        size=np.prod(CDFs_shape) * np.dtype(CDFs_dtype).itemsize
    )

    with ProcessPoolExecutor(initializer=init_worker, initargs=(
        tuple((i, k.name, j.shape, j.dtype)
              for i, j, k in zip(*data))
        + (('CDFs', smCDFs.name, CDFs_shape, CDFs_dtype),),
        tuple((i, tuple((k_.name, j_.shape, j_.dtype)
                        for j_, k_ in zip(j, k)))
              for i, j, k in zip(*lists))
    ), max_workers=None) as ex:
        futures = tuple(ex.submit(compute, i, j) for i, j
                        in it.product(range(5), range(5)))
        for fu in as_completed(futures):
            fu.result()
    print()

    CDFs = np.ndarray(CDFs_shape, dtype=CDFs_dtype,
                     buffer=smCDFs.buf).copy()
    print('CDFs')
    for i in it.chain(data[2], (smCDFs,),
                      it.chain.from_iterable(lists[2])):
        i.close()
        i.unlink()
    # Multiprocessing ends

    # Printing
    slots = ('Flower', 'Plume', 'Sand', 'Goblet', 'Circlet')
    colors = ('red', 'yellow', 'green', 'blue', 'purple')
    fig = go.Figure()
    for i, j in it.product(range(5), repeat=2):
        fig.add_trace(go.Scatter(
            x=CDFs_x[1:], y=CDFs[i, j], line_color=colors[i],
            name=slots[i] + ' ' + str(4 + 4*j),
            visible='legendonly' if j < 4 else True
        ))
    fig.update_layout(
        title=('Score CDFs for <i>Genshin Impact</i> '
               '5-Star Artifacts by Slot and Level'),
        xaxis_title='Score', yaxis_title='Cumulative Probability',
        template='plotly_dark'
    )
    fig.show()