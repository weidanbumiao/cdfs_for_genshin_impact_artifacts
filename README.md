# Score CDFs for Artifacts in *Genshin Impact*
Language options: [English](./README.md), [简体中文](./docs/README.zh-Hans.md)
## Preview
The images below show examples for Crit Values.
### [all_possibilities.py](./all_possibilities/all_possibilities.py) — For all artifacts by slot and level

![cv_20.png](./docs/cv_20.png)

*Level-20 artifacts only*

![cv_all.png](./docs/cv_all.png)

*All 5-star artifacts*
### [certain.py](./certain/certain.py) — For a certain single artifact

![artifact_0.png](./certain/docs/artifact_0.png)

*The artifact which the input stands for*

![graph_0.png](./certain/docs/graph_0.png)

*Output CDF graphs*
## About
The programs offer a way to evaluate artifacts in *Genshin Impact* by setting weights for each affix type and calculating CDFs for weighted sums, i.e. scores, of their values, which is relatively exhaustive, comprehensive and simple. The CDFs are shown in **interactive graphs** based on Plotly.
## Python Implementation
Most of the code and information you may need to change or know and are the same in both programs.

For further information, you can check the links below:
- [About all_possibilities.py](./all_possibilities/README.md)
- [About certain.py](./certain/README.md)
### How to Assign Raw Weights
You can assign weights by editing the ndarray `weights` according to the sequence in comments.
### Ways to Process Raw Weights
The programs offer 2 functions that can be selected for processing raw weights after the definition of `weights`.
#### `directly_process()` — For CV-like ones
When this function is used, the raw weights are directly regarded as ultimate weights and affix values are multiplied directly by them, including those in percentages.
#### `normalize()` — For RV-like ones (including main affixes)
When this function is used, the ultimate weights follow the formula below.

```math
(\text{Ultimate weights})_a =
\begin{cases}
\dfrac{(\text{Raw weights})_a}{(\text{Highest rolls of minor affixes})_a}, & \text{if } a \text{ exist in minor affixes}\\[2ex]
\dfrac{(\text{Raw weights})_a}{(\text{Level-20 main affix values})_a}, & \text{if } a \text{ doesn't exist in minor affixes}
\end{cases}
```

### Other Variables That May Need to Be Changed
Don't forget to make sure the ndarrays in the table below have been set properly before running the programs to prevent data overflow and improve precision.

|Name|Value|Description|
|:---:|:---:|:---:|
|`mini`|<= lowest score of all possible artifacts|Minimum x-axis bound|
|`maxi`|> highest score of all possible artifacts|Maximum x-axis bound|
|`bins`| \\ |Higher values may make CDF graphs look smoother, but lead to larger cumulative errors.|
