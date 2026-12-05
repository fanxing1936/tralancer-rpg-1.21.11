# 路西法终战：最终模型与动作交付

2026-12-05。依据 `docs/LUFINAL-GPT-TASKS.md` 与本地 `docs/LUFINAL-SCRIPT.md` 完成模型素材和补动作。在线 Claude Artifact 本次无法读取，没有声称核对在线后续修订。贴图见 [ART-REPORT.md](ART-REPORT.md)。配音尚未开始：`lines.json` 不存在，未擅自把脚本书当作用户定稿。

本次未修改公共项目代码、`rpg/` 或 `resourcepack/`，未提交或安装游戏包。仓库外现有导出工具新增了 SoundWave 解码支持并保留备份；游戏目录只读，没有下载新程序。

## 四个原作模型

| key / 模型 | 显示部件 | cube / 骨组 | 原作动作 | 补动作 | 原音效 |
|---|---:|---:|---:|---:|---:|
| [satan_heart](../satan_heart_dungeons_ref/satan_heart.bbmodel) | 32 | 817 / 93 | 2 | 4 | 8 |
| [eschaton](../eschaton_dungeons_ref/eschaton.bbmodel) | 92 | 846 / 149 | 26 | 0 | 15 |
| [whisperer](../whisperer_dungeons_ref/whisperer.bbmodel) | 23 | 92 / 69 | 6 | 0 | 64 |
| [leaper](../leaper_dungeons_ref/leaper.bbmodel) | 100 | 461 / 212 | 11 | 0 | 55 |

共45段原作动作、142条原作音效。四目录均有bbmodel、parts、glow骨清单、atlas、model_config、中文SOURCES与本素材的rebuild.py。原始导出在 `D:/agent/dungeons_extract/upgrade/<key>/`，四次最终导出均零失败。音效全为48kHz单声道Ogg Vorbis，逐条ffprobe验证、原游戏路径与哈希见各 `sounds/manifest.json`。

原骨、显示部件、cube、骨组是不同计量。四模型均不超过100显示部件。Satan真两眼、Eschaton十一眼均为独立骨和独立显示部件；配置的 `eye_bones` 或 `eyes_top_to_bottom[].bone` 给出顺序。Eschaton二十一个旋转节段保持独立，源骨与 `segment_J_Spine_*` 映射在配置中，未合并其运动。

原AnimNotify按真实类型、时刻及原引用保存于source-events或配置的clips记录，没有按名字猜测事件。Whisperer原包只有6段动画，未发现独立teleport clip；Vine_Trap是粒子/材质/纹理，没有独立骨骼模型。已提取实际全部资产，没有补造后称作原作提取。

## 转换与用户确认的取舍

提取使用CUE4Parse 1.2.2 / Conversion 1.2.1、UE4.22。转换复用现有generic.py的网格、骨架、UV与动作API。公共dungeons_models.py尚未登记四个新key；为遵守“不改项目代码”，保留其MODELS字典，实际重建入口在各素材目录的rebuild.py。直接运行未登记的公共CLI key仍会失败，集成方应使用这些入口或之后登记，不能把公共命令写成已经可用。

统一源单位采用0.008633902683354115 blocks/cm、内部0.0192模型像素/cm。Eschaton额外明确记录原蓝图CharacterMesh的1.3倍组件缩放，没有拿碰撞箱或占位怪尺寸猜模型高度。Satan在新素材创建阶段统一将rest pivots与几何Y平移+0.6121329426045017模型单位，把idle首帧最低可见足底归零；源通道不因坐标换基改变，原运动中的足底摆动仍保留。

Satan原骨架没有眼关节。依据源三角1630～1637的实际UV与位置，将左右各两片真眼面独立；共享helper其余goo面等变换迁至非眼兄弟骨，所有元素恰好归一个part。通用转换曾从UV包围矩形外推11块幽灵发光片，只删除这些合成误片，全部原网格面保留，中央六条真实光纹也保留。31处重复UV已重烘，避免图集串色。原PNG和目标alpha解码分开保存；粉紫goo取真正T_PinkGoo而非CloudMask。无贴图渐变采用明确标为补做的五档暗紫替代，不冒称恢复原shader。

Eschaton提供32×256的八帧starfield.png及mcmeta，单帧32²、frametime2、不插值。各帧已实际烘成同布局单图集动画条，非星空区域逐像素不变。静态atlas为2048²，动画条2048×16384，material_config记录接法。Blockbench正确加载静态首帧，未把整条压入UV高度；Minecraft动画接入留给后续集成，没有声称移植原屏幕空间shader或已经游戏安装。

跃叶按用户选择从148降至100part，只近似53个静态helper朝向/平面，保留原动态骨、头和花瓣。最大静态对应点位移0.21134789视觉像素、最大法向差11.142611°，原三角各覆盖一次，UV重新烘焙。详见leaper目录static-plane-approximation.json。其原网格含混合权重，现有通用管线取主导骨刚性映射；最终综合误差3.50163px并非都来自叶片近似，没有拿插值误差冒充总误差。

## 最终独立数值检查

公共转换器自带采样会漏掉一些Euler插值误差。本素材重建脚本已按独立检查补必要旋转关键帧，原件PSA/tracks、名称、时长、通知、首末帧及非旋转关键帧保留，未改公共代码。

| 模型 | 最终实测误差（视觉像素） | 范围 |
|---|---|---|
| Satan idle / walk | 0.15151250 / 0.15820850 | ≥120Hz、全部源/输出keys及旧最坏时刻；另测helper清理位移上界0.00016448 |
| Eschaton全部26段 | 综合0.23822201 | 仅5段旋转曲线必要细化，21段原样 |
| Whisperer全部6段 | 综合0.19697596 | Idle原样，其余5段必要细化 |
| Leaper全部11段 | 插值0.19790424；综合3.50162987 | 包含原混合权重刚性映射和获准叶片投影；Idle/Rest原样，9段细化 |

这些是明确离散时间集合的源对应点检查，不是连续时间极值、客户端插值或原引擎GPU逐像素保证。逐段时刻、骨、源顶点、哈希、原生交叉复核见各模型validation/interpolation_refined或validation/final_source_audit。失败历史保留并指向最终结果。

另实际调用现有display_mob.part_model编译四模型全部2216个cube、17728角点，无遗漏或重复、范围合法。编译器会误把helper极小X噪声当旋转轴；只在本次素材里清零与通用合并判断同阈值的小分量，未量化真实角度或改编译器。几何最大位移小于0.000165px，修后Java角点误差均小于0.0007px。见 [逐角审计](validation/part_geometry_audit.md)。

## 十四段补动作

| 模型 | 新动作 | 秒 | 模式 |
|---|---|---:|---|
| 序章路西法 | kneel_down / kneel_idle / kneel_up | 1 / 3 / 1.2 | hold / loop / once |
| 同上 | offer_power / turn_away | 3 / 1 | hold / once |
| Verdant路西法 | descend / spear_plant / look_up | 3 / 1 / 1.5 | loop / hold / hold |
| 米迦勒灵体 | raise_spine / throw_down | 2 / 0.8 | hold / once |
| Satan | pounce / burrow / emerge / stagger | 0.9 / 1.5 / 2 / 4 | once / hold / once / loop |

每模型有同目录_v1备份。三份原项目72段旧动画及其几何、骨架、UV、纹理、配置均保持，只修改新增clip。新提取Satan的源基线及早期候选另存。新增动作只有rotation/position、纯数字，没有scale或整体水平根位移；载体移动由代码负责。钻地、悬浮和扑击的预期入地/离地是明确动作要求。

用户已确认保留原idle约0.033模型单位鞋底端点偏差，保护原动画，只修新片段中间姿态。最终prologue中间采样残余负值上界约0.003模型单位，端点原偏差单列，不声称连续实数绝对零。跪姿采用原整腿刚性造型，一侧跪地、另一脚支撑，没有新建膝骨或改几何。

Verdant旧固定“tip”不是实际可见矛尖。现按逐不透明纹素patch重算，插矛/抬头只沿杆滑约0.619模型像素，双手仍在可见杆身，原生真尖端最低约−1.07e−6px，属于float32数值零。descend真尖端悬空4.061～4.100模型像素。

Satan最终六段从磁盘原生重载。93骨七项接续/loop矩阵差均为0。burrow下降4.280994654格，末全保守几何最高Y约−0.5000001174模型单位，完全地下；emerge首接burrow末、尾接idle首，最后0.5秒精确保持。新pounce/stagger稠密采样残余约5e−5模型单位以内，不把有限采样称为连续数学保证。

### 调用与道具契约

- turn_away保留180°。接原walk时载体承接180°朝向并复位局部根，129骨世界矩阵等价误差约1.78e−15；不能直接切walk让局部朝向转回，也不能称两个局部根通道逐值相等。仅交契约，未改代码。
- 米迦勒举脊骨末双手中点为 `[0.029795599943,4.078076486945,-0.266205358822]`，bbmodel世界坐标、+Y向上，按实际model_scale/16换到格；大脊骨尖端朝−Y。throw_down约0.36秒为本次补做出手锚点，不是原作通知。
- 场D另挂大脊骨前应隐藏旧spine道具；虚影/凡人演员按镜头道具约定隐藏原蛇矛，凡人另隐藏甲翼。原可见附件在部分姿态会穿地；本任务没有暗改visibility或原动画来排除它们。身体/持握动作与实际游戏道具切换分开验收，骨名见 [ANIMATION-REPORT.md](ANIMATION-REPORT.md)。

## 原生与交付边界

四提取模型及十四新增动作均在独立Blockbench验证工程从磁盘重载，原生Timeline.start/loop/pause受控推进、骨与几何矩阵有限。眼睛逐骨隐藏只影响对应眼。后台不自动推进墙钟，因此证据是原生受控播放及明确频率的渲染采样，不是游戏录像。源曲线细化后重新加载并交叉复核旧最坏点。原用户工程未保存覆盖，编辑器保留专用最终Satan项目便于看。

证据见 [native_existing](validation/native_existing/REPORT.md)、[native_extracted](validation/native_extracted/REPORT.md)、[Satan补动作](Satan-ANIMATION-REPORT.md) 和各模型validation。总检查 [delivery_validation.json](validation/delivery_validation.json) 可用 `python -B _tools/lufinal_ref/validate_delivery.py` 复验；最终逐文件清单在各素材目录delivery_manifest.json与 [总清单](validation/final_asset_inventory.json)。

未运行终战实机过场、关卡镜头或技能逻辑联排，未写或安装资源包。材质动画、道具可见组、载体转身交接与动作到技能的调用留给后续集成。配音等待定稿lines.json，没有生成占位语音或修改25句台词。

原作素材版权归Mojang所有；本项目非商业，与Mojang无关联。原文件、派生素材和本次制作/验证程序在各SOURCES中分开记录。
