# 路西法终战补单来源

生成日期为 2026-12-06（Asia/Singapore）。本补单按用户最新决定，全批使用本机 Qwen3-TTS。身份参考采用首次直接生成的干声；游戏内成品用于对比验收。

| 角色 | 实际合成模型 | 身份参考 |
| --- | --- | --- |
| 旁白 | Qwen3-TTS-12Hz-0.6B-Base | 原 OpenAI.fm fable 干声 N01_1 |
| 路西法 | Qwen3-TTS-12Hz-0.6B-Base | 原 OpenAI.fm ash 干声 D01_1 |
| 米迦勒 | Qwen3-TTS-12Hz-0.6B-Base | 首代 Qwen3-TTS-12Hz-1.7B-VoiceDesign 直接生成 M02_1 |
| 敌基督 | Qwen3-TTS-12Hz-0.6B-Base | ash 的 D01_1 身份，独立主声和耳语 |
| 撒旦 | Qwen3-TTS-12Hz-0.6B-Base | ash 的 D01_1 基底，新角色 |
| 艾斯卡顿 | Qwen3-TTS-12Hz-0.6B-Base | 米迦勒首代 M02_1 与 ash D01_1 分别生成后混合，新角色 |

耳语的韵律参考来自另份序章首代耳语，身份仍使用 ash。软件包与权重版本、生成日期及逐文件来源由 provenance.json 记录，最终证据随交付保留。

## 后期

- 旁白、路西法、米迦勒保留原速表演，按统一编码、响度及首尾静音规格处理。
- 敌基督主声与耳语均额外降三个半音，耳语低于主声 12 dB，暗混响约 30% 湿声、2.5 秒衰减。
- 撒旦额外降四个半音，大厅混响约 35% 湿声、3 秒衰减、80 毫秒预延迟；L15 另叠加延迟 30 毫秒且低 9 dB 的同 take。
- 艾斯卡顿独立米迦勒与 ash 声部起音对齐、各减 3 dB 混合，加入约 30% 湿声、2.5 秒衰减的轻微合唱混响。
- 所有最终文件使用 libvorbis 质量参数 6、单声道 48 kHz，归一化目标为 −16 LUFS，真峰值不高于 −1 dBTP，首尾静音约 50 毫秒。逐文件实测与异常见 REVIEW.md 和技术验收记录。

## 实际 AI 来源声明

本次终战英语配音由 Qwen3-TTS 人工智能生成，使用早期合成干声作为角色身份参考，无真人录制。部分身份参考最初由 OpenAI text-to-speech 生成。

原任务书要求的以下英文句为历史模板，描述原计划的 OpenAI 合成来源。实际制作来源以本页角色表为准。

The English voice-over in the final battle is AI-generated (OpenAI text-to-speech); it is not a human voice.

软件包版本为 qwen-tts 0.1.1、torch 2.11.0+cu128、transformers 4.57.3。

逐文件与身份来源证据见 [provenance.json](.redo_20261206/provenance.json)、[米迦勒来源](.redo_20261206/provenance/michael_source_evidence.json)、[说话人向量](.redo_20261206/encoder_evidence.json)、[身份审计](.redo_20261206/identity_audit.json)、[频谱对比](.redo_20261206/spectral_comparison.json)、[音高审计](.redo_20261206/pitch_audit.json) 与 [最终验收](.redo_20261206/acceptance.json)。

## 音区校准与选取记录

米迦勒从同一份首代 M02_1 干声建立说话人参数。正式对白及艾斯卡顿中的米迦勒声部保留共振峰与速度，整体下移两个半音。
旁白 L18 的音区补偿为 -4 个半音，保留语句起伏及原速。
旁白 L25 的音区补偿为 -2.3 个半音，保留语句起伏及原速。

L13 使用与序章 X01 相同的暗混响冲激响应、55 毫秒预延迟与 70∶30 干湿比例。耳语与主声分别生成。双声部混音先对齐起音，需要时延长较短声部以减小两层落字的时间差。

每条入选干声的音源、随机种子、表演指令、校验值以及最终混音的独立检测详见 [验收记录](.redo_20261206/acceptance.json)。

三份固定说话人参数已单独保存，可用于后续续录。ash 与 fable 参数同本批实际生成时记录的 SHA-256 按字节核对，米迦勒参数来自本批生成时直接保存的张量。L25 使用 N04_1 提供朗读韵律，同时保持 N01_1 的 fable 身份参数。

[固定参数](.redo_20261206/voice_vectors/actors.npz) · [路西法最初的 ash](.redo_20261206/anchors/D01_1_openai_native.mp3) · [旁白最初的 fable](.redo_20261206/anchors/N01_1_openai_native.mp3) · [米迦勒首代干声](.redo_20261206/provenance/M02_1.wav)
