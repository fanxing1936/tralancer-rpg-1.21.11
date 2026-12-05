# 撒旦·未完成复仇末影之心：来源与派生说明

> **当前最终状态（2026-12-05）**：32 parts / 6 clips / 8原音效 / 817 cube。原源idle/walk最终综合误差分别0.151512498/0.158208502视觉px；末次helper清理保留几何最大位移另计0.000164471px。 当前依据：`validation/interpolation_refined/final-audit.json`及model_config对应摘要。下文和validation中的早期失败/低采样数字只作历史，当前以此最终结果为准；原数值不删除。

原件从本机《Minecraft Dungeons》只读提取，版权归 Mojang 所有。本项目非商业，与 Mojang 无关联。没有下载素材。导出根为 `D:/agent/dungeons_extract/upgrade/satan_heart/`。导出GLB/PNG/tracks的SHA不是游戏uasset原字节SHA；详细文件哈希见 `validation/source-file-hashes.json`。

## 原件对应

| 交付内容 | 原游戏路径 | 性质 |
| --- | --- | --- |
| 模型网格、parts、v1 | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/SK_ImperfectForm.uasset` | 原1658三角、24骨经平面display转换；32parts/817cube/93groups。 |
| idle | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/Animations/ImperfectForm_Idle.uasset` | 原4.5416665秒；修复眼/发光/地面/UV时曲线数值完全未变。 |
| walk | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/Animations/ImperfectForm_Walk.uasset` | 原1.0833334秒，声音事件0.0463/0.2113秒；来源事件独立保存在source-events.json。 |
| `textures/T_ImPerfectForm.png` | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/T_ImPerfectForm.uasset` | 原PNG完整保存。 |
| `textures/T_ImPerfectFormInvertGlow.png` | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/T_ImPerfectFormInvertGlow.uasset` | 原packed/shader输入PNG完整保存。 |
| `textures/T_PinkGoo.png` | `Dungeons/Content/Actors/Characters/Enemies/PerfectForm/ImperfectForm/T_PinkGoo.uasset` | 原24²PNG完整保存。 |

`materials/eye_glow_decoded.png`保留InvertGlow原RGB，仅用同UV基底Alpha恢复cutout：原RGB与base逐像素相同、原Alpha仅0/1，不能当普通透明albedo。`materials/pink_goo.png`按原T_PinkGoo亮度派生#E070FF粉紫系，不误用CloudMask。`materials/dark_gradient.png`是针对无texture的MI_PerfectForm_Linear_Gradient补做的32²五档暗紫替代，不是提取位图，也不是原shader的精确复现。atlas与bbmodel嵌入纹理由原件/派生材质重烘合成。

## 真实眼面与ghost修复

源模型无眼骨。base的两块紫亮UV岛为48纹素 `[25,14,37,20]`（中央口部/光纹）与16纹素 `[86,21,90,25]`（左右实际眼面复用）。真实眼是source triangles1630..1637、surface800..803，每侧两原面，新增独立控制骨/part，原面几何、UV和父运动保留。中央g799六条留head，不称作眼。

全量扫描G额外17个overlay（全部head）：其中11块无实际source UV三角亮纹素支持，为bbox外推ghost，仅删除这11个合成片，没有删除任何原三角或原网格面。旧按中心X分组还会切断连续光纹，且旧derived眼声明未挂入outliner；已以真实源面修复。原共享whole-glow helper另含6块goo原面，等变换迁至_non_eye sibling，避免眼part重复渲染同时保留这些原面。817元素均恰好一part。全部whole-glow面精确UV三角纹素比例审查未发现不支持项，但仍不称原shader精确复现。

依据：`validation/eye-island-audit.json`、`whole-glow-UV-ratio-audit.json`、`source-glow-fix.json`、`source-fix-verification.json`。固定源网格SHA为`758177698ca9dc5d6de14215df7c444945f011b2cd218f5c1d1df65d353944cd`；重建有hash断言，换源必须重新审计，不能盲套surface编号。

## 地面与UV换基

原idle首帧精确Alpha纹素patch最低Y=-0.6121329426045017。创建派生模型时对全部group.origin及cube.from/to/origin统一Y加0.6121329426045017，原2clip位置/旋转曲线数值不变；归零后同方法最低Y约1.11e-16。config记录source_origin_offset_pixels，示意见`validation/source_origin_reference.png`。

内部单位.0192模型像素/UE cm；共同尺度.008633902683354115格/cm，model_scale7.194918902795097。源高度实测，不按猜测身高拉伸。31个direct source面UV超0..1，已强制走G.bake_tile重复采样后打atlas；canonical保留6clip、v1保留原2clip，只有faces/texture/resolution/atlas变更，geometry/groups/outliner/parts及全部动画dict未改变。证据见validation/uv-merge-verification.json。本key重建脚本有局部UVguard，不改共享转换器。

## 误差边界

旧30Hz owner刚性+静态投影误差最大约0.0008547363视觉像素；G.author稀疏插值检查另为idle.19131555、walk.19523616。二者不能代替最终保存动作的完整误差。

首次独立120Hz加全部source/keytimes检测曾发现idle1.62497844、walk5.98242835视觉像素，已归档失败历史。随后asset-local refine_source仅补源曲线内部旋转key，保持原首末数据与全部position/时长/事件不变，最终独立复验idle0.1515124983、walk0.1582085023视觉像素，低于.25门限。结果见`validation/final-total-source-error.json`、`validation/interpolation_refined/REPORT.md`和`audit_total.py`。这些数值不含额外emission外推/材质近似、游戏渲染或未采样时间；ghost依据另行验证。最后的静态helper数值兼容处理另造成最大0.0001644711视觉像素的世界角点位移，未重采动画，不把该处理前的精确数字冒称为处理后的重新实测。

旧v1、当时6clip与4custom在validation/pre-source-fix*归档；UV合并前版本在validation/pre-UV-*。v1只保存source2clip，新4clip由apply_custom.py按新v1生成，不能把自制动作称为原作提取。

## 原声音

8条原声已保留为Ogg Vorbis单声道48kHz。原导出与重编码后的SHA分列于sounds/manifest.json；重编码不称无损复制。路径如下。

| 交付文件 | 原游戏路径 |
| --- | --- |
| `D6_sfx_mob_imperfectFormSteps-001.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormSteps-001.ogg` |
| `D6_sfx_mob_imperfectFormSteps-002.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormSteps-002.ogg` |
| `D6_sfx_mob_imperfectFormSteps-003.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormSteps-003.ogg` |
| `D6_sfx_mob_imperfectFormSteps-004.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormSteps-004.ogg` |
| `D6_sfx_mob_imperfectFormWhoosh-001.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormWhoosh-001.ogg` |
| `D6_sfx_mob_imperfectFormWhoosh-002.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormWhoosh-002.ogg` |
| `D6_sfx_mob_imperfectFormWhoosh-003.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormWhoosh-003.ogg` |
| `D6_sfx_mob_imperfectFormWhoosh-004.ogg` | `Dungeons/Content/AudioForce/DLC_6/02_audio_soundWave/D6_sfx_mob_imperfectFormWhoosh-004.ogg` |

最终原生Blockbench与游戏集成验收由主线程完成，此处未标为已通过。

## 静态helper编译兼容修正

仅parts.members[1:]、非原sourcebone、satan_heart_前缀的57个静态helper，将绝对值小于1e-3度的Euler分量置0，保留真实主轴任意浮点角；不作22.5度量化。原因是实际DM.part_model选首个非零轴，极小X噪声会抢占实际Y主角。只修改这些group.rotation，源2clip和新4clip动画dict、UV、元素坐标与其他字段完全不动，canonical/v1非动画一致。

保留几何世界角点最大位移0.0001644711视觉像素；Java实际编译逐角最大残差从0.03399958降至0.0005246210视觉像素（门限.01），全部817元素各出现一次。原失败与模型备份保留于validation/helper_axis_cleanup，四模型编译证据见_tools/lufinal_ref/validation/part_geometry_audit.json。rebuild末调用本asset normalize_helpers.py持久复现，不改共享DM。
