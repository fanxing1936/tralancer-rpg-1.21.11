# 撒旦新增四段动作

2026-12-05。模型为本次新提取并修正坐标基准、眼睛和 UV 的 `_tools/satan_heart_dungeons_ref/satan_heart.bbmodel`。32 个显示部件、817 个立方体面片、93 个 Group（其中源骨24），本补动作不增加显示部件，不改几何/UV/眼睛/材质。两段源动画 idle/walk 由提取链维护；本脚本只追加四段原创动作。

| 动作 | 秒 | 模式 | 姿态 |
|---|---:|---|---|
| pounce | 0.9 | once | 六足支撑，前两足抬起约0.52模型单位；蓄力、向前摆击、落足、回idle。长脊柱俯仰限制小幅，避免远端尾部扫入地面 |
| burrow | 1.5 | hold | 低头18°、六足收拢、根骨竖直下沉；末帧完整几何在地下 |
| emerge | 2 | once | 精确从burrow末帧爬出，低头姿态逐渐抬起；1.5～2.0秒严格保持idle首姿 |
| stagger | 4 | loop | 伏低、脊柱轻微波动与抽动，15个现有粉紫裂缝组微向上/前方移，不改眼骨；首末严格闭合 |

最终模型 SHA-256：`51e35fd3d9f55f6c86860a2649796b58b3eda66d5c8b2837ca6ba912c3e5d800`。最终 source-only `_v1`：`dc5c960b00413440010880ae43f224f4572a16d554ca447c53e18157d889a92b`。

所有通道为 rotation / position、线性数值关键帧。数值字符串统一为固定小数，避免编辑器对科学计数法的格式化产生微小接口偏差。根骨只有 Y 竖直运动，X/Z 最大绝对值为0；前扑的前向语义由体内前肢摆击与轻微俯仰表达，世界水平追进由载体负责。

前扑方向另按保存模型核查：前左肢可见轮廓最前 Z 从蓄力0.22秒的约4.534移动到落击0.55秒的约3.098（向模型 -Z 前方摆出约1.436模型单位）；右前肢相应约5.012→4.444。蓄力两前足最低 Y 约0.52，后/中足保持支撑，故不是用整体水平漂移伪造前扑。

`model_config.json` 追加四段 custom clip 的秒数、模式、tick长度和 `custom_animation_metadata`，列出裂缝组、下沉距离、0.5秒保持与采样频率。

## 稠密文件回读

`python _tools/satan_heart_dungeons_ref/validate_custom.py` 从保存的模型重读，与最新 source-only `_v1.bbmodel` 比较：所有非 animations 字段相等，前两段原作动画 dict 相等。规范 JSON 哈希和实际文件 SHA-256 在 `custom-animation-validation.json`，不使用旧版本截图代替最终保存文件。

240 Hz 加全部 key 时刻检查：pounce 217、burrow 361、emerge 481、stagger 961 个时刻。地面使用真实图集 Alpha 非零纹素块裁片角点（按各面 UV 仿射映射），通过完整 Group pivot 链重算世界坐标；另用全部立方体矩形角点作更保守的地下检查。

| 检查 | 结果 |
|---|---|
| idle首→pounce首、pounce末→idle首 | 局部逐通道差0 |
| idle首→burrow首 | 差0 |
| burrow末→emerge首 | 差0 |
| emerge末→idle首 | 差0 |
| emerge最后0.5秒全姿→idle首 | 全部采样差0 |
| stagger loop首末 | 差0 |
| burrow根骨下移 | 9.5200398211模型单位 = 4.2809946540格，超过3格 |
| burrow末全矩形角点最高Y | 约-0.500000117模型单位，完整几何在地面下 |
| pounce最低Y | 约-4.90e-5模型单位，关键帧间线性插值有限误差 |
| stagger最低Y | 约-2.16e-6模型单位 |

本次 source 统一换基 `[0,+0.6121329426045017,0]` 后，idle首最下前左足贴零；最终静态 helper 兼容性清理后约为 `-4.4e-7` 模型单位。原来的负0.612不是最终交付的地面基准，不能在新增动作再次加一遍。原 idle 本身各足有高低差：回接源首姿时保留原姿，其余中间姿态按动作需要校正各足接地。pounce前两足蓄力抬起是设计动作；burrow/emerge有意穿过地面，不适用“每帧所有点都在地面以上”。

## 原生 Blockbench

最终磁盘模型的原生六段时间轴播放、完整骨矩阵与 Alpha 表面采样记录保存在 Satan ref 的 `validation/`。使用独立 `lufinal_native_satan_final2` 工程，不覆盖用户已有工程；调用实际 `Timeline.start/loop/pause` 并以120Hz受控时间差推进，后台RAF并非稳定墙钟实时回放，因此不称整段墙钟观看。精确首末另以 `Timeline.setTime/Animator.preview` 检查。

源两段精度修正、UV修复与静态helper兼容清理全部结束后，已从最终 `51e35f...` 磁盘 SHA 重建专用工程，817立方体、93Group、6段全部实际调用原生时间轴。loop段均越过末帧进入下一轮；burrow hold 停在1.5秒；once段按编辑器行为结束后回开头，精确末帧另采样。每次原生 sweep 前核对磁盘 SHA 与加载 SHA 一致，防止将旧预检误算最终结果。

原生120Hz加全部key采样数：idle 691、walk 220、pounce 116、burrow 193、emerge 260、stagger 522。以图集裁出的6809个表面支撑点变换到原生 Group 局部坐标，通过真实 `Group.mesh.matrixWorld` 评估全身。最终 pounce/stagger 最低约 `-2.151e-6` 模型单位，burrow末全保守角点最高 `-0.5000001174`；源 idle/walk 整段最低分别约 `-0.0023393/-0.0198039`，是保留原作运动的来源，不把它们算成新增片段严格全程贴地。

93个原生骨世界矩阵逐分量比较，idle首→pounce首、pounce末→idle首、idle首→burrow首、burrow末→emerge首、emerge末→idle首、emerge1.5秒→idle首、stagger首→末共七项最大差均严格为0。最终 `validation/native-final-summary.json`、各 `native-<clip>.json`、`native-playback.json` 均保存对应最终模型 SHA。预检被最终同名数据替换，不混作不同版本结论。抽查截图 `validation/native-pounce-0.22.png`。

原作两段的“源码曲线→保存曲线→转换几何”精度由独立提取审计维护，最近通过值 idle约0.151513 / walk约0.158209视觉px；本次四段只追加，不覆盖该精度修正。最终仍是有限采样验证，不是连续实数绝对无穿地或Minecraft实机集成。

## 重建

源提取/UV/坐标基准与原作曲线修正完成后，再运行 `python _tools/satan_heart_dungeons_ref/apply_custom.py`，最后运行 `validate_custom.py`。只复制一次的源 `_v1` 由提取链维护，本脚本不覆盖它。脚本每次从最新 `_v1` 取 idle 首姿和全部骨基准，自动重新计算地面及完整下沉距离；不硬套旧偏移，不自动重跑 source rebuild。更新源时按“重建源→源两段曲线精度修正→追加 custom→验证”的顺序。

未修改项目代码、rpg、resourcepack。Minecraft载体、战斗逻辑、客户端实际播放尚未验收；原作资源版权与来源继续由本 ref 的 SOURCES.md 记录。
