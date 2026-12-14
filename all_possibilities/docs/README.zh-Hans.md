# 《原神》各部位、等级 5 星圣遗物分数 CDF
语言选项：[English](../README.md)、[简体中文](./README.zh-Hans.md)

回到全仓库的 README：[English](../../README.md)、[简体中文](../../docs/README.zh-Hans.md)
## 假设与简化
考虑到不同获取方式中初始 3 副词条圣遗物与初始 4 副词条圣遗物的不同比例，程序将前者定为 75%，后者定为 25%。

你可以通过更改下方代码中的系数 `0.75` 和 `0.25` 精确计算来自不同渠道的圣遗物的 CDF。

```python
    ratios = tuple((0.75*np.pad(ratios[i], ((0, 10),)*4)
                    + 0.25*ratios[i+1]).astype(np.float32)
                   for i in range(5))
```

## 内存需求
测试期间，在一台搭载 16 GB RAM 和一颗 12 线程 CPU 的 Windows 11 PC 上，如果有太多后台程序，程序有时爆内存。

如果这种情况发生，你可以将下方代码中的参数 `max_workers` 更改至一个低于你 CPU 线程数的数、关闭非必要程序，或者将函数 `compute()` 中的计算分块。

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