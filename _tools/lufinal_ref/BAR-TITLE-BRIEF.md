# 路西法终战：三、四阶段血条的花体标题（补单）

只画图，不改项目代码；只写本文件列出的两张图和一份报告。全程用中文写报告。

## 背景

最终 BOSS 路西法的血条是一整张位图横幅：程序画条身，中央是饰物，右侧压一行花体英文标题。

- 一、二阶段的标题已经有了：`_tools/lucifer_boss_ref/bar/title_en_star.png`（The Morning Star）和 `title_en_tree.png`。
- 三、四阶段的饰物你上次已经交了（`art/emblem_satan.png`、`art/emblem_eschaton.png`）。
- 只缺三、四阶段的两张标题。现在游戏里这两段的横幅只有饰物，没有字。

## 要画的两张

| 文件（`_tools/lufinal_ref/art/` 下） | 文字（拼写、大小写必须完全一致） | 主色 |
| --- | --- | --- |
| `title_en_adversary.png` | The Adversary | 撒旦龙血红：亮 `#E04A3C`、中 `#B8322A`、深 `#5A1210` |
| `title_en_eschaton.png` | The Eschaton | 侵染紫：亮 `#C4AEFF`、中 `#A98BFF`、深 `#3A1F60` |

## 规格（和一、二阶段标题完全一样）

规格照 `_tools/lucifer_boss_ref/BAR-BRIEF.md` 的「标题」一节：

- **字体：** 中世纪哥特花体（Blackletter / Fraktur），笔画粗壮、棱角分明，首字母可以稍大。
- **背景：** 透明背景，紧贴文字的横向长条。不要花边、图案或多余文字。
- **尺寸：** 游戏里会缩到约 32 像素高，所以描边要清楚、笔画不能太细。
- **风格参考：** 以 `_tools/lucifer_boss_ref/bar/title_en_star.png` 和 `style_ref_title_pope.png` 为准，只换文字和配色。

**做法：** 和上次的 BAR-BRIEF 一样，用内置 `image_gen` 生成，开透明背景，每张单独生成一次，复制到上表的路径。

- 不要用脚本生成或修改图片。
- 不要棋盘格、纯色底、投影或边框。

## 交付

- 两张 PNG，放在 `_tools/lufinal_ref/art/`。
- `_tools/lufinal_ref/BAR-TITLE-REPORT.md`，写明：
  - 提示词；
  - 每张的像素尺寸；
  - 背景是否为真透明（检查四角和文字间隙的 alpha）。

接图的工作（`add_lucifer_boss_art.py`）由 Claude 做：文件到了，重新构建就会自动用上。
