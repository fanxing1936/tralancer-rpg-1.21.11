# 路西法终战：英语配音重做（补单）

只生成音频，不改项目代码；只在 `_tools/lufinal_ref/vo/` 里写文件。全程用中文写报告。

## 为什么重做

用户 2026-12-06 听完上一版说：「配音问题太大，应该沿用原来的声线。」

上一版（`vo/SOURCES.md`）没有按原任务书 `VO-BRIEF.md` 用 OpenAI 语音合成，而是在本机用 Qwen3-TTS，以序章成品为参考音色再克隆一次。序章的成品本身已经是一轮克隆，结果失真叠加，角色和序章听起来不是同一个人。

## 硬性要求：声线和序章同一角色一致

标准是游戏里序章现在的成品：`resourcepack/assets/rpg/sounds/vo/prologue/*.ogg`，编号见 `_tools/prologue_ref/vo/REVIEW.md`。

| 说话人 | 序章里的参照句 | 怎么生成 |
| --- | --- | --- |
| 旁白 narrator | n01–n05 | OpenAI TTS，声线 **fable**（序章最早的原声） |
| 路西法 lucifer | d01–d06、l01 | OpenAI TTS，声线 **ash** |
| 敌基督 antichrist | x01、x02 | 同路西法的 ash；后期照 `VO-BRIEF.md`（降 3 个半音 + 耳语层 + 暗混响），要和序章 x01 听起来是同一种处理 |
| 撒旦 satan | 无（新角色） | ash，后期照 `VO-BRIEF.md`（降 4 个半音 + 空旷混响），基底必须听得出是路西法的声音 |
| 米迦勒 michael | m01–m04 | 照**序章米迦勒**的做法和参考音色（`prologue_ref/vo/SOURCES.md` 写着 M02_1 是 Qwen3 设计的角色音色）。不要用 onyx，也不要从终战上一版再克隆 |
| 艾斯卡顿 eschaton | 无（新角色） | 米迦勒那条（同上）+ 路西法那条（ash）各生成一条，混法照 `VO-BRIEF.md` |

- 能用原生声线（fable、ash）的，一律直接用 OpenAI 原生合成。不要拿任何成品当参考音色做二次克隆。
- API 密钥从环境变量取，不写进任何文件或日志。
- 朗读文本、表演指令、后期规格、输出格式、自检，全部照原任务书 `VO-BRIEF.md`。台词在 `_tools/lufinal_ref/lines.json`，一字不改。

## 新增的验收：和序章对比试听

`REVIEW.md` 每一行在三个 take 旁边，附上序章同角色的一句参照（新角色写「无」）。用户要能一行里直接 A/B 听。

自检里加一项：每个角色随机挑一个 take，和序章参照句做声纹或频谱对比，报告差异。不能只写「听起来一致」。

## 时长

过场已经整体放慢到 1.35 倍。旧的「时长」只是参考：配音比分镜里的预估长也没关系，分镜会按真实长度顺延。不要为了凑时长加快语速。

## 交付

- 照 `VO-BRIEF.md`：`vo/takes/` 75 个 Ogg、`REVIEW.md`、`picks.json`（全填 1）、`SOURCES.md`。
- 上一版整批移到 `vo/old_qwen_20261205/`，不要删。
- `SOURCES.md` 写清楚每个角色实际用的模型和声线，以及 AI 配音声明（原句照 `VO-BRIEF.md`）。

## 不要做的事

- 不改 `lines.json`，不改项目里任何别的文件。
- 除了生成需要的 API 调用，不下载任何东西。
