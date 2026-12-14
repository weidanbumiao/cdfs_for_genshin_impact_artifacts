import numpy as np
from scipy.signal import fftconvolve
import plotly.graph_objects as go

# input()
user_input = input('main_t, level, (\\): ').split()
main_t, level = map(int, user_input[:2])
times = level // 4
level_ = times * 4
mini, maxi, bins = 0, 110, 4096
CDFs = np.empty((6 - times, bins))
CDFs_x, width = np.linspace(mini, maxi, bins + 1,
                            retstep=True)

minor_t, minor = [], []
for _ in range(4):
    minor_input = input('minor_t, minor: ').split()
    minor_t.append(int(minor_input[0]))
    minor.append(minor_input[1])
minor = np.array(minor, dtype=float)
print('input')


def directly_process():
    global main_initv, main_v, minor_v
    main_initv *= weights
    main_v *= weights
    minor_v *= weights


def normalize():  # To the highest values of minor affixes
    global weights, main_initv, main_v, minor_v
    weights /= minor_v
    main_initv *= weights
    main_v *= weights
    minor_v = weights


main_initv = np.array((
    0.07, 0.07, 0.087, 47, 717, 0,
    0.078, 28, 0.047, 0.093, 0.054,
    0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.087
))
main_v = np.array((
    0.466, 0.466, 0.583, 311, 4780, 0,
    0.518, 187, 0.311, 0.622, 0.359,
    0.466, 0.466, 0.466, 0.466, 0.466, 0.466, 0.466, 0.583
))
minor_v = np.array((
    0.0583, 0.0583, 0.0729, 19.45, 298.75, 23.15,
    0.0648, 23.31, 0.0389, 0.0777, 1,
    1, 1, 1, 1, 1, 1, 1, 1
))  # Extended
weights = np.array((
    # ATK%, HP%, DEF%, Flat ATK, Flat HP, Flat DEF
    0, 0, 0, 0, 0, 0,
    # Energy Recharge, Mastery, CRIT Rate, CRIT DMG, Healing
    0, 0, 200, 100, 0,
    # Anemo, Geo, Electro, Dendro, Hydro, Pyro, Cyro, Physical
    0, 0, 0, 0, 0, 0, 0, 0
))
directly_process()
print('weights')


def main_sc(level):
    return (main_initv + level/20*(main_v-main_initv))[main_t]


amount = 3 if len(user_input) == 3 else 4
init_minor_sc = weights[minor_t][:amount] @ minor[:amount]
CDFs[0] = np.bincount(((
    (main_sc(level) + init_minor_sc - mini) / width
).astype(int),), minlength=bins)

if len(user_input) == 3:
    init_minor_sc = weights[minor_t] @ minor
    CDFs[1] = np.bincount(((
        (main_sc(4) + init_minor_sc - mini) / width
    ).astype(int),), minlength=bins)

if times != 5:
    enhance = [np.zeros((11, 11, 11, 11))]
    enhance[0][7:, 0, 0, 0] = 1 / 16
    enhance[0][0, 7:, 0, 0] = 1 / 16
    enhance[0][0, 0, 7:, 0] = 1 / 16
    enhance[0][0, 0, 0, 7:] = 1 / 16
    for _ in range(amount - times):
        enhance.append(fftconvolve(enhance[-1], enhance[0]))
    enhance_vi = tuple(np.nonzero(i > 1e-8) for i in enhance)
    enhance_v = tuple(i[j]
                      for i, j in zip(enhance, enhance_vi))
    enhance_vi = tuple(np.array(i) for i in enhance_vi)
    print('enhance')

    for i, (vi, v) in enumerate(zip(enhance_vi, enhance_v),
                                2 if amount == 3 else 1):
        CDFs[i] = np.bincount(
            ((main_sc(level_ + 4*i) + init_minor_sc
              + minor_v[minor_t]@vi/10 - mini) / width)
            .astype(int).ravel(), v.ravel(), bins
        )

np.cumsum(CDFs, axis=1, out=CDFs)
# CDFs /= CDFs[:, -1][:, None]
print('CDFs')

fig = go.Figure()
for i, CDF in enumerate(CDFs):
    fig.add_trace(go.Scatter(
        x=CDFs_x[1:], y=CDF,
        name=level if i == 0 else level_ + 4*i
    ))
fig.update_layout(
    title=('Score CDFs for Prospects of Certain 5-Star '
           'Artifact in <i>Genshin Impact</i> by Level'),
    xaxis_title='Score', yaxis_title='Cumulative Probability',
    template='plotly_dark'
)
fig.show()