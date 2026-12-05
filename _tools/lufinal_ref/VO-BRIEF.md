# 路西法终战配音：英语配音生成任务

只生成音频，不改项目代码；只在 `_tools/lufinal_ref/vo/` 里写文件。

**开工条件：** 用户在《路西法终战 · 双语脚本书》（https://claude.ai/artifact/SjiMSgYEFAXCzqWVDmwnjV）里把 25 句台词定稿后，Claude 把它导出成 `_tools/lufinal_ref/lines.json`。没有 `lines.json` 就不要开始。

## 背景

终战的台词是中英双语，配音只配英语，共 25 条 L01～L25。`lines.json` 每条有 `id`、`speaker`、`zh`、`en`、`direction`（脚本书里的配音提示），**不要改它**。

## 怎么生成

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

## 后期处理

- 所有 take：**Ogg Vorbis**（libvorbis，`-q:a 6`），**单声道、48 kHz**，响度归一到 **−16 LUFS**，真峰值 ≤ **−1 dBTP**，首尾静音剪到 50 毫秒。不用 Opus。
- **antichrist（L13）：** 同序章 X01 的做法：降 3 个半音（速度不变）；同句同声线改指令 "whispering, breathy, almost inaudible" 再生成一条耳语，同样降调，以 −12 dB 叠在主声下；大而暗的混响（湿声约 30%，尾音约 2.5 秒）。
- **satan（L11、L14、L15、L16）：** 降 4 个半音（速度不变）；空旷的大厅混响（湿声约 35%，尾音约 3 秒，带约 80 毫秒预延迟）。L15 另把同一 take 延迟 30 毫秒、−9 dB 叠一层，像几个身体同时在说。
- **eschaton（L19、L20、L21）：** onyx 和 ash 各生成一条，按开头对齐后各 −3 dB 混成一条；再加合唱式混响（湿声约 30%，尾音约 2.5 秒，轻微 chorus）。每个 take 用同一编号的 onyx 与 ash 各一条混。
- 处理完再做一遍响度归一和首尾剪裁。

## 输出

```
_tools/lufinal_ref/vo/
  takes/<编号>_1.ogg  <编号>_2.ogg  <编号>_3.ogg     共 75 个文件
  REVIEW.md          表：编号 · 说话人 · 英文 · 三个 take 的时长（秒，一位小数）
  picks.json         {"L01": 1, ...} 先全部填 1，用户听完改
  SOURCES.md         模型名与版本、每个角色实际用的声线、生成日期，以及：
                     "The English voice-over in the final battle is AI-generated (OpenAI text-to-speech); it is not a human voice."
```

## 自检

1. 25 × 3 个 take 都在，`OggS` 开头、vorbis、单声道、48 kHz（`ffprobe` 核对）。
2. 每个文件响度 −16 ± 1 LUFS，真峰值 ≤ −1 dBTP。
3. 时长 0.4～15 秒；L13、L23 等长句与脚本书「时长」相差超过 1.5 秒的写进报告（分镜会按真实长度顺延，但要知道）。
4. REVIEW.md 的英文与 `lines.json` 逐字一致。

## 不要做的事

- 不改 `lines.json`，不改项目里任何别的文件。
- 除生成所需的 API 调用（以及缺 ffmpeg 时安装它）外，不下载任何东西。
