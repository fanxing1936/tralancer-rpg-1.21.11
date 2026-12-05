# 艾斯卡顿原作模型来源与转换

> **当前最终状态（2026-12-05）**：92 parts / 26 clips / 15原音效 / 846 cube。26原段最终综合误差最大0.238222003视觉px。 当前依据：`validation/interpolation_refined/final-audit.json`及model_config对应摘要。下文和validation中的早期失败/低采样数字只作历史，当前以此最终结果为准；原数值不删除。

本地只读提取 Minecraft Dungeons，版权归 Mojang 所有。本项目非商业，与 Mojang 无关联。

- 网格：`Dungeons/Content/Actors/Characters/Enemies/PerfectForm/SK_PerfectForm`，1799个三角全部一次覆盖。
- 39原骨完整保留，21个J_Spine源骨重命名segment_前缀，未合并旋转节段；映射见segment_source_mapping.json。
- 11个源眼骨独立可控，世界静止质心从上到下排序见eyes.json；发光骨见glow_bones.json。
- 平面转换后按材质分离可见显示部件，共92个，未合并跨旋转骨。
- 26个原动作全保留，含Charge composite，原duration和AnimNotify记于clips.json；实际最大骨/顶点误差按有效scale验证。
- 原纹理无损复制到textures/T_*.png。T_PerfectFormGlow原Alpha仅0/1，是packed/shader输入，未当透明albedo直接使用；保留RGB并恢复T_PerfectForm同UV Alpha。
- MI_PerfectForm_Glow_2按原T_PinkGoo纹理亮度乘#E070FF，非误选CloudMask。
- MI_PerfectForm_Linear_Gradient原无贴图、依赖shader，本地生成32²×8帧starfield.png替代，非原作shader精确复现；atlas_animated.png将每帧重新烘焙，其他材质重复，共8帧。mcmeta不插值，frametime2。Blockbench预览固定atlas第一帧。
- 原蓝图CharacterMesh组件scale1.3单列actor_scale；内部unit=.0192、共同因子.008633902683354115格/cm产生model_scale=7.194918902795097，游戏最终缩放应乘actor_scale。源高度仅记录实测值，不按猜测高度拉伸。
- sounds目录既有15个音效文件保留；来源清单见sounds/manifest.json。

未验证：原shader屏幕星空、云扰动与渲染混合无法在静态display模型精确复现；native截图和实际游戏集成由主线程验收。
