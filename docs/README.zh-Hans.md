# 《原神》中圣遗物的分数 CDF
语言选项：[English](../README.md)、[简体中文](./README.zh-Hans.md)
## 预览
下方的图片展示了双爆分的案例。
### [all_possibilities.py](../all_possibilities/all_possibilities.py) ——各部位、等级的所有圣遗物
![cv_20.png](./cv_20.png)

仅20级圣遗物

![cv_all.png](./cv_all.png)

所有五星圣遗物
### [certain.py](../certain/certain.py) ——特定单独圣遗物

![artifact_0.zh-Hans.png](../certain/docs/artifact_0.zh-Hans.png)

输入代表的圣遗物

![graph_0.png](../certain/docs/graph_0.png)

输出的CDF图像
## 关于
这些程序通过为每一种词条设定权重，并计算它们值的加权和——即分数——的 CDF，提供了一种相对全面、详尽、简易的评估《原神》圣遗物的方式。CDF 被通过基于 Plotly 的**可交互图像**展示。
## Python实现
大部分你可能需要更改或了解的代码和信息在所有程序中是一样的。

你可以查看下方的链接以获取进一步的信息：
- [关于 all_possibilities.py](../all_possibilities/docs/README.zh-Hans.md)
- [关于 certain.py](../certain/docs/README.zh-Hans.md)
### 如何设定原始权重
你可以通过按照注释中的顺序编辑 ndarray `weights` 以设定权重。
### 处理原始权重的方法。
程序提供了 2 个可在 `weights` 的定义后被选择用于处理原始权重的函数。
#### `directly_process()` ——为类双爆分分评分标准设计
使用这个函数时，原始权重被直接视为最终权重，并且词条数值被它们直接乘，包括那些以百分数形式存在的。
#### `normalize()` ——为类有效词条评分标准设计（包括主词条）
使用这个函数时，最终权重遵循下方的公式。

```math
\text{最终权重}_a =
\begin{cases}
\dfrac{\text{原始权重}_a}{\text{副词条最高档位}_a}, & \text{如果 } a \text{ 存在于副词条}\\[2ex]
\dfrac{\text{原始权重}_a}{\text{主词条 20 级数值}_a}, & \text{如果 } a \text{ 不存在于副词条}
\end{cases}
```

### 其他可能需要更改的变量
在运行程序前，别忘了确保下方表格中的 ndarray 已被妥善设定以避免数据溢出并提升精确度。

|名称|值|描述|
|:---:|:---:|:---:|
|`mini`|<= 所有可能圣遗物的最低分|x 轴下限|
|`maxi`|> 所有可能圣遗物的最高分|x 轴上限|
|`bins`| \\ |更高的值可能让 CDF 图像看起来更平滑，但造成更大的累计误差。|