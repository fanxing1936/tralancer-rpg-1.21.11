# 格斗模式（武器战技）：绘制任务

只画图，不改项目代码；只在 `_tools/arts_ref/` 里写文件。全程用中文写报告。

背景：玩家切进「格斗模式」后，每类武器有一套战技（技能 1～5、连段、切手技）。屏幕下方的 Actionbar 显示当前武器类别、五个技能槽的就绪/冷却、连段数。短刀沿用地下城小刀贴图，不在这批里。

## 流程

照 `_tools/forge_art/BRIEF.md` 的两步做：

**第一步：定造型。** 用内置 `image_gen` 生图，透明背景。
- 按下面的分组各出一张，保存到 `raw/<组名>.png`。
- 提示词追加到 `raw/REPORT.md`。
- 这一步不要用脚本生成或修改图。

**第二步：逐像素重画。** 在真实的 16×16 画布上重画，不再用 `image_gen`。
- 写 Python 脚本 `art/draw.py`，用像素矩阵、固定坐标和离散调色板，经 Pillow 输出 PNG。
- 第一步的图只作造型参考，不要缩放取色。

## 硬性要求（项目 `ART-STYLE.md` §4、§5）

- **尺寸：** 每张严格 **16×16**。本包贴图只用 16 或 32 网格，这批全部 16。
- **透明：** Alpha 只有 0 和 255。不要半透明、抗锯齿和渐变噪点。
- **光源：** 左上。高光在左上，阴影在右下。
- **描边：** 用比本体暗两档的同色相，不用纯黑。
- **层次感（用户明确否决过平涂版本）：**
  - 每种材质至少 5 档：描边、深影、中间、亮面、高光。
  - 每张 14 到 24 色，16 网格最多 32 色。
- **禁止：** 文字、数字、字母、背景、投影底、棋盘格。不要复制其他作品的角色或构图。
  - 技能槽里的数字和连段数由我们用原版 Unifont 字形烘焙（§5 规定位图层文字一律取 Unifont），你不画数字。

## 组 1：短刀 —— 取消（用户 2026-12-02）

用户：「这个系统需要用到的贴图重绘，特效风格统一一下，不重绘已经使用的地下城贴图」。
短刀继续用包里现有的地下城小刀贴图（`eternal_knife`、`chill_gale_knife`、`resolute_tempest_knife`），**不画 `dagger_*.png`**。

格斗模式的战斗特效（刀光、月牙斩、斜劈、旋风斩、冲击环、星芒、拖尾、地面法阵、高阶圣印）也**不用你画**：
已由 `_tools/add_arts_fx_art.py` 从《Minecraft Dungeons》原作的战斗特效贴图统一加工（同一条白灰色阶、运行时按武器着色），
成品对照表在 `_tools/arts_ref/fx_contact_sheet.png`。下面组 2、组 3 的 HUD 图标请和这张对照表放在一起看，保持同一种干净的像素风。

## 组 2：武器类别图标（`raw/classes.png`，输出 `art/hud/class_<类>.png`）

格斗模式的 Actionbar 最左边一格，告诉玩家「现在拿的是哪一类」。七张共用一套画法：
- 一个武器的**正面剪影**，斜放 45°；
- 金属部分用暗金三档 `#8F7430` / `#C9A646` / `#FFF2A8`，木柄、皮条用暗褐；
- 外沿一圈 1 格深紫黑 `#2A2230` 描边，保证在天空、雪地、岩浆前都看得清。

| 文件名 | 类别 | 剪影 |
| --- | --- | --- |
| `class_sword.png` | 长剑 | 一把直剑，十字护手 |
| `class_dagger.png` | 短刀 | 一把短匕首，与组 1 同剪影的简化版 |
| `class_axe.png` | 战斧 | 单刃战斧，斧刃朝右 |
| `class_mace.png` | 重锤 | 原版重锤的方头锤 |
| `class_spear.png` | 长枪 | 一支长枪，菱形枪头，杆子贯穿对角线 |
| `class_bow.png` | 长弓 | 一张弓，弓弦拉直 |
| `class_crossbow.png` | 劲弩 | 一把正面的弩，弩臂横张 |

七张要同一个视觉重量：包围盒都在 12–14 格，线宽一致。在 8 个 GUI 单位的高度下，并排要能一眼分清。

## 组 3：技能槽、连段、切手技（`raw/slots.png`，输出 `art/hud/*.png`）

| 文件名 | 是什么 | 画面 |
| --- | --- | --- |
| `slot_ready.png` | 技能槽·就绪 | 一个方形槽框：外圈 1 格暗金 `#8F7430`，内圈 1 格亮金 `#FFF2A8`，四角各一个亮金小方点。框内是实心深底 `#100010`（中间留 10×10 给我们叠数字）。整体看起来是「亮着、可以按」。 |
| `slot_cd.png` | 技能槽·冷却 | 与 `slot_ready` **完全同形**。框换成灰两档 `#4A505C` / `#2A2E38`，没有四角亮点，深底不变。整体看起来是「熄着、在等」。 |
| `combo_high.png` | 高阶连段 | 三道交叉的斩痕，汇成一个向上的尖芒。芯是亮金 `#FFF2A8`，向外过渡到受难红 `#FF3300` 和暗红 `#8A1C00`。看起来是连击打到顶了。 |
| `swap.png` | 切手技 | 一长一短两把刃交叉，外面绕一道首尾相接的弧形箭头。刃用暗金三档，箭头用青 `#62D9E8` / `#E8F4FF`。意思是「换手，接一招」。 |

要求：
- `slot_ready` 和 `slot_cd` 的像素外形必须逐格一致，只换颜色。游戏里两张来回切，外形一跳就穿帮。
- 中间 10×10 的深底不要放任何花纹，数字由我们叠上去。
- 我们会用脚本把 Unifont 的 1～5 叠进槽框，得到 `slot_<n>_ready` / `slot_<n>_cd` 十个字形。你只交两张空框。

## 组 4：技能格物品栏图标（`raw/skills.png`，输出 `icons/c<类>k<招>.png`，共 35 张）

用户 2026-12-02：格斗模式里快捷栏 1–5 格在**物品栏里显示技能图标**，拿在手里仍是武器本身。现在是占位图（武技特效帧缩成 16 格 + 深色底框，按武器类别着色）。请交正式图：

- 规格：16×16，自带颜色（我们不再着色），透明底。七类 × 五招，文件名 `c<类编号>k<招编号>.png`。类编号 1 长剑、2 短刀、3 战斧、4 重锤、5 长枪、6 长弓、7 劲弩。招名和说明见 `arts_core.py` 的 `CLASSES`，图鉴「武技 · 格斗模式」一节也有整表。
- 同一招号在七类里是同一个**定位**，画面要能看出来：1 突进（向前的冲势）、2 连斩（多道刃痕）、3 控制（锁、钉、缠）、4 范围（一圈冲击）、5 远程（飞出去的东西）。
- 底框：35 张共用同一个外形。深底 `#16141A`，外圈 1 格暗金 `#6E5C32`，和组 3 的槽框同一家族。框里的图案按武器类别取色，主色和组 2 的类别图标保持一致。
- 冷却时我们会关掉附魔光泽，所以图本身不要画「发光」效果。
- 直接输出到 `_tools/arts_ref/icons/`，`add_arts_icons.py` 会自动换掉占位图，缺哪张就那张继续用占位。

## 我们这边怎么用（供参考，你不用做）

- **HUD 字形：** 16×16 原图放进位图字体，`height 8`、`ascent 7`，与锻造源图标（`rpg:forge_src`）、世界词缀图标同一规格。这样正好是 2 texel / GUI 单位，与 Actionbar 下层的原版字形同一像素密度。
  - 连段数字不画：用 `build_combat_prompt_font.py` 里的 Unifont 烘焙法另出一套字形。
- 码位和字体文件名由格斗模式的生成器（`add_arts.py`）分配，你不用管。

## 交付与自检

输出到这些路径，文件名严格照写：

```
_tools/arts_ref/raw/daggers.png            第一步造型（组 1）
_tools/arts_ref/raw/classes.png            第一步造型（组 2）
_tools/arts_ref/raw/slots.png              第一步造型（组 3）
_tools/arts_ref/raw/skills.png             第一步造型（组 4）
_tools/arts_ref/raw/REPORT.md              提示词
_tools/arts_ref/art/draw.py                逐像素重画脚本
_tools/arts_ref/art/hud/class_sword.png    16×16
_tools/arts_ref/art/hud/class_dagger.png   16×16
_tools/arts_ref/art/hud/class_axe.png      16×16
_tools/arts_ref/art/hud/class_mace.png     16×16
_tools/arts_ref/art/hud/class_spear.png    16×16
_tools/arts_ref/art/hud/class_bow.png      16×16
_tools/arts_ref/art/hud/class_crossbow.png 16×16
_tools/arts_ref/art/hud/slot_ready.png     16×16
_tools/arts_ref/art/hud/slot_cd.png        16×16
_tools/arts_ref/art/hud/combo_high.png     16×16
_tools/arts_ref/art/hud/swap.png           16×16
_tools/arts_ref/icons/c1k1.png … c7k5.png  16×16，35 张（组 4）
_tools/arts_ref/art/preview.png            预览
_tools/arts_ref/art/validation.json        自检数据
_tools/arts_ref/art/REPORT.md              说明
```

- **`art/preview.png`：** 每组各占一行（组 4 排成 7 行 × 5 列），6 倍最近邻放大，图标之间留 2 个图标宽的透明空隙。
  - 第一行三把短刀的左边，并排放 `ref/ref_blades.png` 里对应的三把原版剑。
  - 第二、三行另出一份 1 倍原大、垫深灰底 `#3A3A40` 的版本，看在 Actionbar 上的实际观感。
- **`art/validation.json`：** 每张的尺寸、色数、Alpha 取值、包围盒、SHA-256。另外写一项 `slot_ready` 与 `slot_cd` 的 Alpha 通道是否逐格相同。
- **自己看一遍预览**，不合格就继续改：
  1. 三把短刀是否同剪影，能否和同档原版剑配成一对；
  2. 七个类别图标在原大下是否分得清；
  3. 两张槽框的外形是否一致；
  4. 组 4 同一招号的五个定位在七类里是否一眼认得出，35 张底框外形是否一致；
  5. 是否比参考图更平。
- **`art/REPORT.md`：** 写每组用了几档明暗、色数、做过哪些自检，以及没做到的地方。做完一组在 `art/DONE.txt` 写一行。
