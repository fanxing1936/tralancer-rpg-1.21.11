# 路西法终战：贴图绘制任务

只画图，不改项目代码；只在 `_tools/lufinal_ref/` 里写文件。全程用中文写报告。

依据：《路西法 · 四阶段终局 BOSS 策划书》（https://claude.ai/artifact/VWD7MdsBYP6RQ2L83aQaQe）的「特效与贴图」一节，以及《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV）四段过场的分镜。

## 流程

照 `_tools/forge_art/BRIEF.md` 的两步做：
1. **定造型：** 用内置 `image_gen` 生图，透明背景，每组一张，存 `raw/<组名>.png`，提示词追加到 `raw/REPORT.md`。这一步不用脚本。
2. **逐像素重画：** 写 `art/draw.py`，在真实的 16×16 或 32×32 画布上用像素矩阵、固定坐标和离散调色板经 Pillow 输出 PNG。第一步的图只作造型参考，不缩放取色。

## 硬性要求

- **尺寸：** 只用 16×16 或 32×32（下表写明）。序列帧 = 多帧竖排成一张条（例如 8 帧 32 → 32×256），另附同名 `.png.mcmeta`（`frametime` 写在表里）。
- **透明：** Alpha 只有 0 和 255。不要半透明、抗锯齿、渐变噪点。
- **可着色的特效图**（表里标「白灰」）：只用白到中灰的 5～7 档灰，不带色相。游戏里按阶段和领主颜色运行时着色（和武技、米迦勒特效同一套做法）。对照看 `_tools/arts_ref/fx_contact_sheet.png`，保持同一种干净的像素风。
- **有固有色的图**（表里标「固有色」）：左上光源；描边用比本体暗两档的同色相，不用纯黑；每种材质至少 5 档。
- **禁止：** 文字、数字、背景、投影底、棋盘格；不复制别的作品的角色或构图。

## 清单

| 组 | 文件（`art/` 下） | 尺寸 | 类型 | 内容 | 用在 |
| --- | --- | --- | --- | --- | --- |
| 光柱 | `pillar_seg.png` | 32×32 ×8 帧，frametime 2 | 白灰 | 一段竖直光柱，中心最亮、两侧渐暗（用硬边的 3～4 条带表现，不用渐变），帧间向上流动 | 场 B 64 格光柱、场 C 两道光柱、场 D 天缝的光 |
| 光柱 | `pillar_cap.png` | 32×32 | 白灰 | 光柱顶端的散开光冠 | 同上 |
| 过场 | `dragon_shadow.png` | 32×32 | 白灰 | 龙的剪影：双翼展开、龙首抬起，正面略偏 | 场 B 2–7 秒 |
| 过场 | `pentagram_inv.png` | 32×32 | 白灰 | 倒五芒星，线条 2 格粗，外圈一个圆 | 场 B 16 秒 |
| 过场 | `crack_purple.png` | 32×32 ×4 帧，frametime 3 | 白灰 | 裂纹从中心向外爬开的 4 个阶段 | 场 B 13 秒 |
| 过场 | `eye_open.png` | 16×16 ×4 帧，frametime 2 | 固有色 | 一只紫色竖瞳眼睛从闭到睁 | 场 B 裂纹里的眼睛 |
| 过场 | `sky_rift.png` | 32×32 | 白灰 | 天空裂开的一道竖缝，缝边锯齿 | 场 D |
| 过场 | `omen_ring.png` | 32×32 | 白灰 | 地面预兆圈：两道同心圆 + 内圈一圈羽纹 | 场 D 脊骨落点 |
| 七柱环 | `sigil_<lord>.png` ×7（pride、envy、sloth、gluttony、wrath、lust、greed） | 32×32 | 白灰 | 七罪罪印，各领主一个记号，七个同一套线条粗细 | 罪柱柱顶 |
| 七柱环 | `sigil_duet_<a>_<b>.png` ×3（envy_wrath、sloth_gluttony、lust_greed） | 32×32 | 白灰 | 两个罪印交叠合成的「合奏」印 | 三阶段七罪合奏 |
| 七柱环 | `pillar_crystal.png` | 32×32 | 白灰 | 罪柱熄灭后的水晶化状态（立方体贴面用） | 场 C 之后 |
| 七柱环 | `chain_seg.png` | 16×16 | 白灰 | 细光链的一节 | 借权时柱顶连到路西法 |
| 罪果 | `fruit_green.png`、`fruit_ripe.png`、`fruit_burst.png` | 16×16 | 青涩：固有色；成熟、碎裂：白灰 | 青涩的果、成熟的果、碎裂的果 | 二阶段七罪果 |
| 罪果 | `golden_apple.png` | 16×16 | 固有色 | 金苹果，金色带一点紫色暗部 | 二阶段树冠、三阶段场边 |
| 虚空 | `rift.png` | 32×32 ×8 帧，frametime 2 | 固有色 | 竖立的虚空裂隙，紫芯红边，帧间蠕动 | 三阶段裂隙伏击 |
| 虚空 | `void_pool.png` | 32×32 ×8 帧，frametime 3 | 固有色 | 俯视的虚空池面，翻涌 | 场 C 起的坑心虚空池 |
| 虚空 | `void_puddle.png` | 32×32 ×8 帧，frametime 3 | 固有色 | 地面虚空斑，蠕动 | 四阶段虚空喷吐 |
| 虚空 | `corrupt_ground.png` | 32×32 | 白灰 | 侵染地表的贴花，边缘是裂纹 | 三阶段爬行痕、侵染蔓延 |
| 虚空 | `charge_band.png` | 16×16 | 白灰 | 冲锋预警带的一节（可平铺） | 四阶段冲锋 |
| 虚空 | `void_orb.png`、`energy_shard.png` | 16×16 | 白灰 | 旋转的虚空弹；发光的小菱形能量弹 | 四阶段虚空喷吐、激光风车 |
| 虚空 | `void_crystal.png` | 32×32 | 固有色 | 虚空水晶的贴面 | 四阶段激光风车 |
| 虚空 | `shadow_disc.png` | 16×16 | 白灰 | 圆形影子贴花 | 三阶段真实与虚妄 |
| 升级 | `wing_pair.png` | 32×32 | 白灰 | 一对展开的羽翼 | 一阶段高踞 / 失坠 |
| 升级 | `throne.png` | 32×32 | 白灰 | 王座剪影 | 王座回绝、傲慢者的僭越 |
| 升级 | `eden_gate.png` | 32×32 | 白灰 | 伊甸之门剪影（双开门、门楣有枝叶） | 失乐园 |
| 升级 | `flame_sword.png` | 32×32 | 固有色 | 火焰的剑，竖放，剑身是火 | 火焰的剑 |
| 演员 | `lucifer_phantom.png`、`lucifer_mortal.png` | 与 `_tools/prologue_lucifer_dungeons_ref/atlas_possessed.png` 同尺寸同 UV | 固有色 | 前者：同一套衣装的灰白版（只剩权的虚影，冷灰，不带金色）；后者：去掉一切光效与金饰的凡人版本，粗布色 | 场 B–D 路西法虚影 |
| 血条 | 三、四阶段横幅的中央饰物 | 照 `_tools/lucifer_boss_ref/BAR-BRIEF.md` 的规格 | 固有色 | 三阶段「撒旦」：龙血红与紫裂纹；四阶段「艾斯卡顿」：紫色冠冕 | 三、四阶段血条 |

不用画的：冲击环、爆闪、星芒、斩弧、羽毛、烟雾、神光（沿用武技与米迦勒特效库）；裂纹 `T_Cracks` 和光束 `T_Guardian_Beam`（沿用 Dungeons 战斗特效）；巨型脊骨（直接放大米迦勒战的脊骨模型）；生命树节点（沿用原质十阶的节点图标）。

## 交付

```
_tools/lufinal_ref/
  raw/<组名>.png、raw/REPORT.md
  art/draw.py、art/<文件>.png（+ .png.mcmeta）
  art/contact_sheet.png     全部成品放大 8 倍排一张，按上表分组，深灰底
  ART-REPORT.md             每张的尺寸、帧数、用色数，没做到的地方
```

## 自检

1. 每张尺寸是 16 或 32 的整数倍（序列帧按帧计），Alpha 只有 0 和 255。
2. 标「白灰」的图没有任何带色相的像素（R=G=B）。
3. 序列帧都有 `.png.mcmeta`，帧数与表一致。
4. `contact_sheet.png` 和 `_tools/arts_ref/fx_contact_sheet.png` 放一起看风格一致。
