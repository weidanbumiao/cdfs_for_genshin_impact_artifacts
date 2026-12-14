# Score CDFs for Prospects of Certain 5-Star Artifact in *Genshin Impact* by Level
Language options: [English](./README.md), [简体中文](./docs/README.zh-Hans.md)

Back to the README for the whole repository: [English](../README.md), [简体中文](../docs/README.zh-Hans.md)
## About
The program shows the prospect CDFs of your input artifact at the original level and levels of every subsequent multiple of 4, i.e. the levels where the artifact's minor affixes get enhancements.
## Input Format

|For ones with just 3 minor affixes|For ones with 4 minor affixes|
|---|---|
|Main affix type ␣ Level ␣ \\<br>1st minor affix type ␣ 1st minor affix value<br>2nd minor affix type ␣ 2nd minor affix value<br>3rd minor affix type ␣ 3rd minor affix value<br>Unactivated minor affix type ␣ Unactivated minor affix value|Main affix type ␣ Level<br>1st minor affix type ␣ 1st minor affix value<br>2nd minor affix type ␣ 2nd minor affix value<br>3rd minor affix type ␣ 3rd minor affix value<br>4th minor affix type ␣ 4th minor affix value|

*"␣" symbols stand for spaces.*

Types should be input as numbers following the sequence below (starting from 0), which are the same as the comments for the ndarray `weights`.

0. ATK Percentage
1. HP Percentage
2. DEF Percentage
3. ATK
4. HP
5. DEF
6. Energy Recharge
7. Elemental Mastery
8. CRIT Rate
9. CRIT DMG
10. Healing Bonus
11. Anemo DMG Bonus
12. Geo DMG Bonus
13. Electro DMG Bonus
14. Dendro DMG Bonus
15. Hydro DMG Bonus
16. Pyro DMG Bonus
17. Cyro DMG Bonus
18. Physical DMG Bonus

## An Example
The example is for Crit Values.
### Artifact in Game

![artifact_0.png](./docs/artifact_0.png)

### Input in Terminal

```
main_t, level, (\): 2 0 \
minor_t, minor: 8 0.031
minor_t, minor: 6 0.052
minor_t, minor: 4 239
minor_t, minor: 7 16
```

*":" symbols and words before them are prompts. You just need to input spaces in the format above.*
### Output Graph

![graph_0.png](./docs/graph_0.png)