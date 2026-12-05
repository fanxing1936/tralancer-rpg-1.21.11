# 已有三模型补动作独立复核

2026-12-05。本次首先检查前序已有十段新增动作，保留其设计，修复 turn_away 新片段的两手末帧位置衔接，以及 Verdant 插矛/抬头的真实可见矛尖接地。以下离线数值来自本次读取磁盘文件重新计算，Blockbench 原生复核由主线程串行补充，旧 MODEL-REPORT 中的原生回放描述不作为本次已执行证据。

## 基线保持与动画格式

运行 `python _tools/lufinal_ref/validate_existing_animations.py`，结果见 `existing-animation-validation.json`。三份同目录 `_v1.bbmodel` 的所有非 animations 字段与当前文件深比较相等，包括几何、骨架、纹理、UV、配置；原有 animations 数组前缀逐项相等。验证文件保存 SHA-256 和规范 JSON 哈希，可复跑。

| 模型 | 原动画→当前 | 新增动画 | 秒 / 模式 |
|---|---:|---|---|
| 序章路西法 | 41→46 | kneel_down / kneel_idle / kneel_up | 1 hold / 3 loop / 1.2 once |
| 同上 | 同上 | offer_power / turn_away | 3 hold / 1 once |
| Verdant 路西法 | 9→12 | descend / spear_plant / look_up | 3 loop / 1 hold / 1.5 hold |
| 米迦勒灵体 | 22→24 | raise_spine / throw_down | 2 hold / 0.8 once |

十段动画仅有 rotation、position，全部数值有限，全部 linear，无越界时间或同通道重复时刻。新增数量恰为 5+3+2；没有额外动画。

## 局部通道衔接

缺失 position、rotation 通道按零比较。kneel_down→kneel_idle→kneel_up→idle、offer_power→idle、descend→spear_plant→look_up、raise_spine→throw_down→idle 的逐通道最大差均为 0。米迦勒 idle→raise_spine 为 0；序章 idle 末→kneel_down 首有 `7.99e-15` 的浮点差。kneel_idle、descend 的 loop 首末通道差均为 0。

turn_away 末帧与未经变换的 walk 首帧通道并不相等，直接差最大 360°（含等价 Euler 表达），不能写为直接衔接通过。遵循该动作明确要求保留原地转身 180°，调用方必须在切换到原 walk 同时将载体世界朝向加 180°，并复位局部根骨，才能承接动作的世界朝向。

本次发现前序 turn_away 两手末位置还存在额外偏差，使上述契约下全骨世界矩阵仍最大差 `0.15805955`。已仅对该新增片段的 J_L_Hand/J_R_Hand position 曲线施加 smoothstep 末端补差，保持起点不变并精确接原 walk 首位置。修改前片段保存在 `turn_away-before-endpoint-fix.json`，补差在 `turn-endpoint-fix.json`，可复跑脚本 `repair_turn_endpoint.py` 幂等。仅替换该动画 JSON 文本范围，其他模型字节未重写。修复后离线重建 129 骨，turn_away 末与“载体世界 Y +180° × 原 walk 首”的最大矩阵分量差为 `8.88e-16`；见 `group-new-clips-validation.json/turn_away_carrier_contract`。本次不修改项目代码，原生复核与实机集成由主线程分别验收。

## Verdant 蛇矛独立解算

运行 `python _tools/lufinal_ref/validate_verdant_new_clips.py`，结果见 `verdant-new-clips-validation.json`。从保存的 ArmatureBone 局部 TRS、父子关系和 bind 逆矩阵独立解算，复用已有审计文件的基础矩阵函数与既有语义握点坐标，不调用动作生成器。最终覆盖所有 key 时刻与 480 Hz 网格（包括 240 Hz 补正关键帧的中间时刻）；三个动作分别 1445、481、722 个时刻。

| 动作 | 右手到枪杆轴最大距离 px | 真正可见矛网格最低 Y 范围 px |
|---|---:|---:|
| descend | 8.36e-15 | 4.06108402～4.10032521 |
| spear_plant | 8.99e-15 | -3.56e-15～4.08065735 |
| look_up | 3.78e-15 | -3.56e-15～-1.77e-15 |

左手在 descend 微张，不接枪杆；在 spear_plant 收到枪杆，末帧到“握点→矛尖”轴线距离 `3.46e-13` px，look_up 保持在 `3.47e-13` px 内。这里的枪杆轴线使用已批准语义 grip→tip；原件的 base 语义点不与该轴线严格共线，不能将 base→tip 当作持握枪杆中心线。

落矛末帧右手 `[0,18,-9.918089819777]`，左手 `[0,21.927842442262,-7.790649519078]`（浮点近零取整，仅展示值）。这些是模型像素，不能与序章 Group 模型的小单位混用。

本次查出前序报告把 tip 语义点（贴图纹素中心）当成真实矛尖，漏掉下方约 `0.54439544` px 的可见轮廓；也不能反过来把前后两张带 alpha 大矩形的透明角点当实体。新验证器对每个网格 UV 矩形按真实贴图非透明纹素裁剪，取每个可见纹素块角点，再施加原实际刚性 skin 矩阵。原始全部矩形角点最低可到 -3.49 px，真实 alpha 剪裁前 plant 末最低只有 -0.54439544 px。

仅修复新增 `spear_plant/look_up` 的 J_R_Weapon position，使武器沿当前枪杆轴向上滑不足 `0.620` px；双手与双臂姿态、肩到手长度不变，握的是杆上相邻位置。右手旧语义握点到手的距离因此变为约 0.61912 px，不再要求旧纹素中心永远与手重合。以真实网格前片 UV 投影验证：末帧右手从 `(18.5,19.5)` 移到 `(18.01609294,18.95560456)`，仍是 alpha255 木杆纹素；左手末投影 `(21.50750845,22.88344700)` 为 alpha255 杆饰。全部采样右手投影均为非透明，plant 自 0.72 秒起及整个 look_up 的左手投影均为非透明。该证据结合轴线距离证明手没有移出持握杆的可见范围；不声称复杂手指碰撞验收。

补正以 240 Hz 写位置 key，落下运动中另保留 0.0002 px 的保守余量，于 0.75 秒前收敛为零并保持。用独立 480 Hz 网格检查 key 之间中点，最低负值只剩约 `7e-15` 浮点误差；这是有限采样精度，不是连续解析碰撞证明。

`descend` 保持原动作，真实矛最低仍离地超过 4 px，满足悬浮斜矛要求（原任务书未要求必须正好5）。修复前两段片段备份为 `spear_plant-before-visible-tip-fix.json` / `look_up-before-visible-tip-fix.json`；修复记录 `verdant-visible-tip-fix.json`；脚本 `repair_verdant_ground.py`。只改这两个新增片段 position 文本范围，原9段与几何复核仍完全相同。

## 仍需原生复核的接触与握姿

用户已明确确认：保留原动画和原 idle 端点约 0.033 模型单位的脚底偏差，只修新增动作的中间接触，不再将原端点偏差作为未授权阻断。原生 Alpha 阳性面有 Blockbench 约 0.001 几何厚度，测得原 idle 首右腿最低 `-0.0331653043`（零厚度数学角点为 `-0.0321945751`）。

已根据 `validation/native_existing/lufinal_validation_prologue_final.json` 的原生 120 Hz 双腿最低点与 parent inverse，对新增 kneel_down/kneel_up/offer_power/turn_away 中间双腿 position 作有符号修正：穿地上移、悬空下移。所有片段的首末局部 pose 字典严格逐值不变；kneel_idle 原本约 1e-9 贴地，不改。父空间 world-up 方向从原生矩阵提取，并验证所有原生关键时刻一致到 1e-10。第一与最后 1/120 秒为继承原端点偏差的短过渡，不声称连续实数绝对零。中间最终原生插值容差由重载复核记录给出。

修复脚本 `repair_prologue_contact.py`，记录 `prologue-contact-fix.json`，各片段修前以 `<clip>-before-contact-fix.json` 保存。最大腿位置补差：跪下/起身右约 0.02244，献力右 0.03317，转身右 0.04019、左 0.13473 模型单位。只改新增片段腿 position，不改原41段、几何、UV、材质、根骨水平位移；基线审计重跑通过，turn_away 180° 世界矩阵契约因端点未变而仍通过。

最终原生重载 240 Hz 加全部 key 结果见 `validation/native_extracted/prologue-contact-summary.json`：扣除首末短过渡，kneel_down/up 中间负值绝对量不超过 `8.62e-5` 模型单位，offer_power 约零，turn_away 右腿不超过 `2.28e-5`，左腿 key 约零但 key 之间的最低点切换仍有 `-0.002762324` 模型单位插值下界。以 `0.003` 模型单位作为本次有限采样贴地容差记录，不能写成连续完全无穿地。

最终 Verdant 原生真实 opaque 纹素裁片 1832 点重载核验见 `validation/native_extracted/REPORT.md`：descend 真可见最低 `4.0610838～4.1003251` px，plant/look_up 最低约 `-1.07e-6` px（renderer Float32 误差量级），plant 左手握杆轴距离最大 `0.0002296` px，其余约 `6e-7` 内。三段均再次调用原生时间轴播放。数学双精度和原生 Float32 的数值界限分别保留，不混写为同一精度。

米迦勒 Group 独立矩阵重建复现双手末帧：左手 `[-0.06677358996547,4.15715236462403,-0.40698702244699]`、右手 `[0.12636478985173,3.99900060926496,-0.12542369519660]`，中点 `[0.02979559994313,4.07807648694450,-0.26620535882180]`，为模型单位；不是游戏格数。巨型脊骨由代码另挂，应把自身持握基准对准逐帧两手中点，尖端朝世界 -Y。raise_spine 末与 throw_down 首的双手、Weapon 和 spine 骨世界点在本次数值重建中相同。实际另挂巨型脊骨几何并未在本任务创建，不能声称已验收实际握持碰撞。

## 全身附件风险定位

本次新增 `validate_group_new_clips.py`，按 Group 的 pivot 链和立方体自身旋转重建全身包围角点；仅纳入至少一个贴图面 UV 区域含非透明像素的立方体，但保留整块立方体角点，因此是保守界限，不等于逐像素可见表面碰撞。结果见 `group-new-clips-validation.json`，覆盖 120 Hz 与所有 key。

序章腿部结果复现原报告：原 idle 首右腿 `-0.0321945751433`、左腿 `+0.0057899110171`，kneel_idle 双腿接触到约 `4e-17`。然而全身最低点属于原有 `Lucifer_SerpentSpear`：idle 首 `-1.33042727`、kneel 末 `-1.91959445`、offer_power 中间约 `-2.06340650`。米迦勒最低附件为 `michael_spirit_spine_041`：idle 首 `-0.79737089`，raise_spine 中间约 `-2.24616994`。均为模型单位，不能仅凭腿接触宣称全身无穿地。

这些原有武器几何的可见性、原生表面和过场是否隐藏原武器须由主线程明确；当前不能默默排除它们。本次没有为规避检查而改几何、材质、可见性或原动画。

接入建议明确列为候选契约，未实施：米迦勒使用另挂巨型脊骨时，`requires_hidden_bones=["spine"]`（包括下级 `michael_spirit_spine_041`）；序章无持矛演出若经导演确认空手，则 `requires_hidden_bones=["Lucifer_SerpentSpear"]`。只有接入方确实按该契约隐藏后，才能在该演员实例的身体接触验收中排除原道具。本次磁盘模型 visibility 仍保持原值。

以上是有限采样与保存文件数学审计，不是连续碰撞证明，也不是 Minecraft 客户端验收。
