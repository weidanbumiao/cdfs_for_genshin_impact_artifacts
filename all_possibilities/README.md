# Score CDFs for *Genshin Impact* 5-Star Artifacts by Slot and Level
Language options: [English](./README.md), [简体中文](./docs/README.zh-Hans.md)

Back to the README for the whole repository: [English](../README.md), [简体中文](../docs/README.zh-Hans.md)
## Assumptions and Simplifications
Considering different proportions of artifacts with 3 initial minor affixes to ones with 4 in different acquisition methods, the program determines 75% for the former and 25% for the latter.

You can compute CDFs for artifacts from different channels precisely by changing the coefficients `0.75` and `0.25` in the code below.

```python
    ratios = tuple((0.75*np.pad(ratios[i], ((0, 10),)*4)
                    + 0.25*ratios[i+1]).astype(np.float32)
                   for i in range(5))
```

## Memory Requirements
The program sometimes runs out of memory on a Windows 11 PC with 16 GB RAM and a 12-thread CPU during the tests if there are too many background processes.

You can change the argument `max_workers` in the code below to a number less than your CPU's thread count, close unnecessary processes, or chunk the computation in the function `compute()` if this occurs.

```python
    with ProcessPoolExecutor(initializer=init_worker, initargs=(
        tuple((i, k.name, j.shape, j.dtype)
              for i, j, k in zip(*data))
        + (('CDFs', smCDFs.name, CDFs_shape, CDFs_dtype),),
        tuple((i, tuple((k_.name, j_.shape, j_.dtype)
                        for j_, k_ in zip(j, k)))
              for i, j, k in zip(*lists))
    ), max_workers=None) as ex:
```