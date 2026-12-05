# 路西法终战 · GPT / Codex 全部任务

2026-12-05。用户已批准动工。这一份把 GPT / Codex 在这次终战里要做的三项任务写在一起，每项都是独立的任务书，按下面的顺序做；三份原件也在 `_tools/lufinal_ref/`（MODEL-BRIEF.md、ART-BRIEF.md、VO-BRIEF.md）。

| 顺序 | 任务 | 什么时候开始 | 交付到 |
| --- | --- | --- | --- |
| 1 | 模型提取与补动作 | 现在 | `_tools/<key>_dungeons_ref/`、`_tools/lufinal_ref/MODEL-REPORT.md` |
| 2 | 贴图绘制 | 现在（可与 1 并行） | `_tools/lufinal_ref/raw/`、`art/`、`ART-REPORT.md` |
| 3 | 英语配音生成 | 用户在脚本书里定稿 25 句台词、Claude 导出 `_tools/lufinal_ref/lines.json` 之后 | `_tools/lufinal_ref/vo/` |

对照文件：四段过场的分镜、台词与动作清单见 `docs/LUFINAL-SCRIPT.md`（双语脚本书）；玩法见策划书 https://claude.ai/artifact/VWD7MdsBYP6RQ2L83aQaQe 。三项任务都只在指定目录写文件，不改项目代码，不碰 `rpg/`、`resourcepack/`。

# 任务一 · 路西法终战：模型提取与动作任务

只做模型和动画，不改项目代码。产物写在下面指定的目录里，全程用中文写报告。

依据：
- 《路西法 · 四阶段终局 BOSS 策划书》（Claude Docs，https://claude.ai/artifact/VWD7MdsBYP6RQ2L83aQaQe）
- 《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV），其中「动作清单」一节是本任务第二部分的来源

### 第一部分：从 Minecraft Dungeons 提取四个原作模型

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

### 第二部分：补动作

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

### 自检

1. 四个提取模型都能用 `_tools/dungeons_models.py` 跑通，部件数 ≤ 100，`model_config.json` 有动作时长和眼睛骨清单。
2. 新加的每段动作在 Blockbench 里播放：首末帧衔接、贴地、没有 `scale` 通道。
3. 报告 `_tools/lufinal_ref/MODEL-REPORT.md`：每个模型的部件数、合并了什么、动作清单与时长、没做到的地方。

### 不要做的事

- 不改项目代码，不改已有动画，不碰 `rpg/`、`resourcepack/`。
- 原作资源只在本地使用，`SOURCES.md` 照例写明版权归 Mojang。
- 除导出工具需要的依赖外，不下载任何东西。


# 任务二 · 路西法终战：贴图绘制任务

只画图，不改项目代码；只在 `_tools/lufinal_ref/` 里写文件。全程用中文写报告。

依据：《路西法 · 四阶段终局 BOSS 策划书》（https://claude.ai/artifact/VWD7MdsBYP6RQ2L83aQaQe）的「特效与贴图」一节，以及《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV）四段过场的分镜。

### 流程

照 `_tools/forge_art/BRIEF.md` 的两步做：
1. **定造型：** 用内置 `image_gen` 生图，透明背景，每组一张，存 `raw/<组名>.png`，提示词追加到 `raw/REPORT.md`。这一步不用脚本。
2. **逐像素重画：** 写 `art/draw.py`，在真实的 16×16 或 32×32 画布上用像素矩阵、固定坐标和离散调色板经 Pillow 输出 PNG。第一步的图只作造型参考，不缩放取色。

### 硬性要求

- **尺寸：** 只用 16×16 或 32×32（下表写明）。序列帧 = 多帧竖排成一张条（例如 8 帧 32 → 32×256），另附同名 `.png.mcmeta`（`frametime` 写在表里）。
- **透明：** Alpha 只有 0 和 255。不要半透明、抗锯齿、渐变噪点。
- **可着色的特效图**（表里标「白灰」）：只用白到中灰的 5～7 档灰，不带色相。游戏里按阶段和领主颜色运行时着色（和武技、米迦勒特效同一套做法）。对照看 `_tools/arts_ref/fx_contact_sheet.png`，保持同一种干净的像素风。
- **有固有色的图**（表里标「固有色」）：左上光源；描边用比本体暗两档的同色相，不用纯黑；每种材质至少 5 档。
- **禁止：** 文字、数字、背景、投影底、棋盘格；不复制别的作品的角色或构图。

### 清单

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

### 交付

```
_tools/lufinal_ref/
  raw/<组名>.png、raw/REPORT.md
  art/draw.py、art/<文件>.png（+ .png.mcmeta）
  art/contact_sheet.png     全部成品放大 8 倍排一张，按上表分组，深灰底
  ART-REPORT.md             每张的尺寸、帧数、用色数，没做到的地方
```

### 自检

1. 每张尺寸是 16 或 32 的整数倍（序列帧按帧计），Alpha 只有 0 和 255。
2. 标「白灰」的图没有任何带色相的像素（R=G=B）。
3. 序列帧都有 `.png.mcmeta`，帧数与表一致。
4. `contact_sheet.png` 和 `_tools/arts_ref/fx_contact_sheet.png` 放一起看风格一致。


# 任务三 · 路西法终战配音：英语配音生成任务

只生成音频，不改项目代码；只在 `_tools/lufinal_ref/vo/` 里写文件。

**开工条件：** 用户在《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV）里把 25 句台词定稿后，Claude 把它导出成 `_tools/lufinal_ref/lines.json`。没有 `lines.json` 就不要开始。

### 背景

终战的台词是中英双语，配音只配英语，共 25 条 L01～L25。`lines.json` 每条有 `id`、`speaker`、`zh`、`en`、`direction`（脚本书里的配音提示），**不要改它**。

### 怎么生成

- 用 OpenAI 的语音合成（`gpt-4o-mini-tts`，或当时更好的、支持 `instructions` 表演指令的模型）。API 密钥从环境变量取，不写进任何文件或日志。
- 朗读文本 = 该条的 `en`，一字不改；不读说话人名字，不加语气词。
- 表演指令 = 下表的「角色基调」+ 一个空格 + 该条的 `direction`。
- **每条 3 个 take**，让用户挑。

| speaker | 角色 | 声线 | 角色基调 |
| --- | --- | --- | --- |
| narrator | 旁白 | fable | An old storyteller reading scripture aloud: slow, unhurried, reverent, close to the microphone. |
| lucifer | 路西法 | ash | Lucifer: a young man's baritone, proud and controlled, rarely raises his voice. |
| michael | 米迦勒 | onyx | The archangel Michael: low, calm, grave authority, like a judge; never sneering. |
| antichrist | 敌基督 | ash | Lucifer's own voice, but something else speaks through it: slow, almost tender, certain. |
| satan | 撒旦 | ash | Something enormous and hollow speaking from deep below; slow, contemptuous, every word heavy. |
| eschaton | 艾斯卡顿 | onyx 与 ash 各生成一条 | No emotion at all, like reading out a law; slow and even. |

声线以生成时实际提供的为准，换了的写进 `SOURCES.md`。这些声线和序章同一角色用的一致（见 `_tools/prologue_ref/vo/SOURCES.md`）。

### 后期处理

- 所有 take：**Ogg Vorbis**（libvorbis，`-q:a 6`），**单声道、48 kHz**，响度归一到 **−16 LUFS**，真峰值 ≤ **−1 dBTP**，首尾静音剪到 50 毫秒。不用 Opus。
- **antichrist（L13）：** 同序章 X01 的做法：降 3 个半音（速度不变）；同句同声线改指令 "whispering, breathy, almost inaudible" 再生成一条耳语，同样降调，以 −12 dB 叠在主声下；大而暗的混响（湿声约 30%，尾音约 2.5 秒）。
- **satan（L11、L14、L15、L16）：** 降 4 个半音（速度不变）；空旷的大厅混响（湿声约 35%，尾音约 3 秒，带约 80 毫秒预延迟）。L15 另把同一 take 延迟 30 毫秒、−9 dB 叠一层，像几个身体同时在说。
- **eschaton（L19、L20、L21）：** onyx 和 ash 各生成一条，按开头对齐后各 −3 dB 混成一条；再加合唱式混响（湿声约 30%，尾音约 2.5 秒，轻微 chorus）。每个 take 用同一编号的 onyx 与 ash 各一条混。
- 处理完再做一遍响度归一和首尾剪裁。

### 输出

```
_tools/lufinal_ref/vo/
  takes/<编号>_1.ogg  <编号>_2.ogg  <编号>_3.ogg     共 75 个文件
  REVIEW.md          表：编号 · 说话人 · 英文 · 三个 take 的时长（秒，一位小数）
  picks.json         {"L01": 1, ...} 先全部填 1，用户听完改
  SOURCES.md         模型名与版本、每个角色实际用的声线、生成日期，以及：
                     "The English voice-over in the final battle is AI-generated (OpenAI text-to-speech); it is not a human voice."
```

### 自检

1. 25 × 3 个 take 都在，`OggS` 开头、vorbis、单声道、48 kHz（`ffprobe` 核对）。
2. 每个文件响度 −16 ± 1 LUFS，真峰值 ≤ −1 dBTP。
3. 时长 0.4～15 秒；L13、L23 等长句与脚本书「时长」相差超过 1.5 秒的写进报告（分镜会按真实长度顺延，但要知道）。
4. REVIEW.md 的英文与 `lines.json` 逐字一致。

### 不要做的事

- 不改 `lines.json`，不改项目里任何别的文件。
- 除生成所需的 API 调用（以及缺 ffmpeg 时安装它）外，不下载任何东西。

