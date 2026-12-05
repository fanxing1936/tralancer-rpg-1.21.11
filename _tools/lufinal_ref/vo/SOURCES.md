# 路西法终战英语配音来源

2026-12-05（新加坡时间）。英文台词和表演提示由用户确认，来自 `docs/LUFINAL-SCRIPT.md`。该文件的 SHA-256 为 `5a1dec05a2d862ca2fb0ccb89f7810e43d395af96dae5084e3e66db76d5a83bc`。

本次在本机使用 Qwen3-TTS 0.1.1 生成独立录音。主要模型为 `Qwen3-TTS-12Hz-0.6B-Base`，按句将已经确认的表演提示与朗读正文分别传入模型。序章的合成音色参考来自 `_tools/prologue_ref/vo/上一版配音.zip`。

| 角色 | 本次音色参考 |
|---|---|
| 旁白 | `N01_1.ogg`，序章 fable 音色 |
| 路西法 | `D01_1.ogg`，序章 ash 音色 |
| 米迦勒 | `M02_1.ogg`，序章 Qwen 设计音色 |
| 敌基督 | 路西法音色的主声，独立耳语使用 `Qwen3-TTS-12Hz-1.7B-VoiceDesign` |
| 撒旦 | 路西法音色，后期降调四个半音 |
| 艾斯卡顿 | 米迦勒和路西法音色各一条 |

米迦勒和艾斯卡顿的米迦勒声部沿用序章音色。原简报中的 onyx 在本地版由 `M02_1.ogg` 取代。L13 主声及耳语均降三个半音，耳语混入电平为相对主声 −12 dB。L15 另混入延迟 30 毫秒、衰减 9 dB 的同条声音。艾斯卡顿的两条录音对齐起音，各衰减 3 dB 后混合，再加轻微合唱。三种角色混响配置及响度处理见 `master_audio.py`。

输出为 libvorbis `-q:a 6`、48 kHz 单声道。试听表标出与分镜估时相差超过 1.5 秒的版本。音频指标、逐文件哈希和台词转写核对见 `QA.json`。

L13 第 2 版的耳语层以气声为主，第 1、3 版带有较明显的轻声发声。L13 第 2、3 版的混音在基础自动转写中各有一处误识别，原声转写及补充设置下的混音转写与定稿一致。台词核对使用本地自动转写。

The English voice-over in the final battle is AI-generated with Qwen3-TTS using synthetic voice references. No human performer recorded these lines.
