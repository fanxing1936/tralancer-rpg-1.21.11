# 路西法终战：模型提取与动作任务

只做模型和动画，不改项目代码。产物写在下面指定的目录里，全程用中文写报告。

依据：
- 《路西法 · 四阶段终局 BOSS 策划书》（Claude Docs，https://claude.ai/artifact/VWD7MdsBYP6RQ2L83aQaQe）
- 《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV），其中「动作清单」一节是本任务第二部分的来源

## 第一部分：从 Minecraft Dungeons 提取四个原作模型

照第二批原件替换的做法（`docs/DUNGEONS-MODELS.md`）：
- 用 `D:\agent\dungeons_extract\exporter` 的导出工具（CUE4Parse 1.2.2 / Conversion 1.2.1，UE 4.22）。导出放到 `D:\agent\dungeons_extract\upgrade\<key>\`。
- 再用 `_tools/dungeons_models.py <key>` 转成 `_tools/<key>_dungeons_ref/`：`.bbmodel`、`parts.json`、`glow_bones.json`、`atlas.png`、`model_config.json`、`SOURCES.md`。
- 游戏目录只读。

| key | 原作 | 包内路径 | 用在 | 要的动作 |
| --- | --- | --- | --- | --- |
| `satan_heart` | 复仇末影之心·未完成形态 | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/`（`BP_ImperfectFormCharacter`、`SK_ImperfectForm`、`T_ImPerfectForm`、`MI_PerfectForm_Glow`） | 三阶段「撒旦」 | 原作只有 `ImperfectForm_Idle`、`ImperfectForm_Walk` 两段：照提取。其余见第二部分 |
| `eschaton` | 复仇末影之心·复仇形态 | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/`（`BP_PerfectFormCharacter`，网格与材质按蓝图组件找） | 四阶段「艾斯卡顿」 | `Animation/` 下全部：Intro、Idle、Walk、WalkReverse、Turn_Clockwise / AntiClockwise、Charge_In / Charge、VoidSpew_In / Loop / Out、EndermiteScatter_*、EndermiteFeast_*、VoidPool_Enter / Exit、VoidPull_In / Loop / Out、LaserPinwheel_In / Loop / Out、Death |
| `whisperer` | 低语者 | `Dungeons/Content/Actors/Characters/Enemies/Whisperer/`（另有 `Vine_Trap/`） | 二阶段召唤 | 全部（含瞬移、缠绕） |
| `leaper` | 跃叶 | `Dungeons/Content/Actors/Characters/Enemies/Leaper/` | 二阶段召唤 | 全部（含起跳、砸地） |

要求：
- **部件数：** 每个模型最多 100 个部件（显示实体）。超出时先用 `merge` 合并静止的小骨（眼、牙、鳞片），在 `SOURCES.md` 写明合并了哪些。
- **复仇形态的星空材质：** 原作是末地星空材质，做不了。把那部分贴图换成 8 帧的发光动画条（32×32 一帧，竖排），做法同贝利尔的旋涡；粘液裂缝用粉紫 `#E070FF` 系。
- **眼睛：** 两个形态身上的眼睛单独成骨并写进 `glow_bones.json`（过场要逐个点亮、熄灭）。在 `model_config.json` 里列出眼睛骨的名字和从上到下的顺序。
- **节段：** 复仇形态会旋转的节段保持为独立骨，名字带 `segment_` 前缀。
- **原作事件时刻：** 有 AnimNotify 的（出手、落地、发射）照例写进 `model_config.json`。
- **音效：** 四个怪在 `AudioForce` 下的原作音效（`DLC_5/Mobs/.../WaveWhisperer`、`DLC_audio/DLC_Mob_soundCue/Whisperer`、复仇末影之心相关的 `DLC_6` 音效）导出成 Ogg Vorbis 单声道 48 kHz，放到 `_tools/<key>_dungeons_ref/sounds/`，在 `SOURCES.md` 列出原路径。

## 第二部分：补动作

只加动画，已有的动画一段都不改。通道只用 `rotation` 和 `position`（转换器读不了 `scale`）；世界里的移动由代码平移载体完成，动画不要整体水平漂移；动作之间首末帧严格相等；地面 = 模型原点所在的平面，不穿地也不离地。每份改之前先复制一份加 `_v1` 后缀。

| 模型文件 | 动作名 | 时长 | 循环 | 内容 |
| --- | --- | --- | --- | --- |
| `satan_heart`（上面提取的） | `pounce` | 约 0.9 秒 | once | 前肢抬起、向前扑击、落地，回到 idle |
| 同上 | `burrow` | 约 1.5 秒 | hold | 低头、整个身体向下钻进地面（下沉 3 格以上，末帧完全在地面以下） |
| 同上 | `emerge` | 约 2 秒 | once | `burrow` 的反向起手：从地下爬出，最后抬头停 0.5 秒；首帧 = `burrow` 末帧，末帧 = `idle` 首帧 |
| 同上 | `stagger` | 约 4 秒 | loop | 「消化」破绽：身体伏低、裂缝张开（裂缝骨张开或前移）、轻微抽动 |
| 序章路西法（`_tools/prologue_lucifer_dungeons_ref/prologue_lucifer.bbmodel`） | `kneel_down` / `kneel_idle` / `kneel_up` | 1 / 3 / 1.2 秒 | hold / loop / once | 真正单膝跪地（序章三领主那一套的标准：一膝着地、另一脚踏稳、低头），保持，起身 |
| 同上 | `offer_power` | 约 3 秒 | hold | 双手向上托起，像把一团光递上去，最后双臂缓缓垂下 |
| 同上 | `turn_away` | 约 1 秒 | once | 原地转身 180°，末帧接 `walk` 首帧 |
| 现有最终 BOSS 一阶段蛇形路西法（`_tools/lucifer_ref/separate/lucifer_verdant.bbmodel`） | `descend` | 约 3 秒 | loop | 悬浮下降姿势：双臂微张、蛇矛斜指地面，衣摆轻飘 |
| 同上 | `spear_plant` | 约 1 秒 | hold | 双手把蛇矛插进地面 |
| 同上 | `look_up` | 约 1.5 秒 | hold | 抬头直视前上方（可照序章路西法的 look_up 搬） |
| 米迦勒灵体（`_tools/michael_spirit_dungeons_ref/michael_spirit.bbmodel`） | `raise_spine` | 约 2 秒 | hold | 双手举过头顶、尖端朝下地握住一根巨型脊骨（脊骨由代码另挂显示实体，动作只摆双手握姿，握点在两手之间并写进报告） |
| 同上 | `throw_down` | 约 0.8 秒 | once | 把脊骨向正下方掷出，双臂随势下压 |

## 自检

1. 四个提取模型都能用 `_tools/dungeons_models.py` 跑通，部件数 ≤ 100，`model_config.json` 有动作时长和眼睛骨清单。
2. 新加的每段动作在 Blockbench 里播放：首末帧衔接、贴地、没有 `scale` 通道。
3. 报告 `_tools/lufinal_ref/MODEL-REPORT.md`：每个模型的部件数、合并了什么、动作清单与时长、没做到的地方。

## 不要做的事

- 不改项目代码，不改已有动画，不碰 `rpg/`、`resourcepack/`。
- 原作资源只在本地使用，`SOURCES.md` 照例写明版权归 Mojang。
- 除导出工具需要的依赖外，不下载任何东西。
