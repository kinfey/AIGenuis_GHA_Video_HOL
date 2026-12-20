# 04 · 用电影镜头讲述探月任务：选择风格

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**12 分钟 · 将你的创作偏好写成可复用的说明，再把两个章节合成一部一分钟的短片。**

在实验 3 中，你决定了旁白要说什么。现在，你要决定怎么说，以及给配乐留多少时间。实验 5 还会用到这些偏好。

## 创建风格技能

在 **production-engine** 分支上新建会话。保持 **New worktree** 关闭，这样就能继续使用实验 3 的文件。

观看一段 [NASA 的 Artemis II 动画](https://www.youtube.com/watch?v=Ke6XX8FHOHM)，记下你喜欢的一个细节和它出现的时间。如果无法播放，可以告诉 Copilot 你自己的想法，并说明这不是视频里的内容。

[Artemis II](https://www.nasa.gov/mission/artemis-ii/) 是一次飞掠月球的任务。第二章中的登月情节是虚构的。

将下方整段内容作为一条消息发送。Copilot 只需创建 `SKILL.md`。

## 在 Copilot 中发送以下提示词

```text
只创建 .github/skills/reference-style/SKILL.md。从第一个单独占一行的 --- 开始，将直到消息末尾的内容原样保存。不要运行技能。说明每个输入项的用途以及省略时会怎样。

---
name: reference-style
description: Turn a participant's observations about a reference video or their own preferences into reusable video style instructions. Save only the approved version to work/style.md.
---

# Choose a video style

## Inputs

| Input | What it means | If omitted |
|---|---|---|
| `reference` | A link to a video or a description of a moment in it. | Ask for a preference in the participant's own words. A video is optional. |
| `moment` | A timestamp or scene and the detail the participant noticed. | Ask which moment stood out. Skip this if there is no reference. |
| `preference` | What the participant likes and why, such as a short line that leaves room for music. | Ask what they want the audience to notice or feel. |
| `avoid` | Anything to leave out, such as a long introduction. | Ask once. If they have no preference, omit this section. |

## Discuss the reference

1. Respond in the participant's language. Use what they already told you. Ask only for missing details.
2. Describe only what you can see or hear. If you cannot play the reference, say so and ask what the participant noticed. Distinguish their observations from your suggestions.
3. Do not download or copy the reference video, narration or audio. Ask before sharing private media. Use only the workshop's original score where the project includes music.

## Draft the instructions

1. Show a short draft in chat. Turn each preference into a direction the next storyboard can follow. For example, "I like hearing the music before arrival" could become "Use one short sentence just before arrival."
2. Cover the participant's choices about tone, pacing, wording and what to avoid. Keep the directions reusable across stories and languages. Leave out reference links, timestamps and private details.
3. Keep each shot to five seconds. Explain when a request would require changing the programmed animation or audio mix. Do not promise those changes or edit the engine.

## Review and save

1. Ask whether to revise, approve or cancel. Show the complete draft after each change. Wait for explicit approval of the latest version.
2. If the participant cancels, leave any existing file untouched. If `work/style.md` already exists, confirm replacement before overwriting it.
3. Save the approved directions as UTF-8 Markdown in `work/style.md`. Show the path and stop. Do not draft a storyboard or render a video.
```

查看保存的文件。依次单独发送以下命令：

```text
/skills reload
```

```text
/skills
```

确认列表中有 `reference-style` 和 `produce-video`。

## 选择风格

```text
请使用 reference-style，参考 https://www.youtube.com/watch?v=Ke6XX8FHOHM 。问我喜欢哪些细节，想改哪些地方。
```

告诉 Copilot 你记下的时间和喜欢那个片段的原因。例如，你可以要求在抵达前缩短旁白，留出时间听配乐。审阅风格说明，提出修改意见。批准后，确认 Copilot 已将说明保存到 `work/style.md`。

## 制作第二章

```text
请使用 produce-video，选择 cinematic 项目，按照 work/style.md 中的说明继续修改后的科普故事，不要重复开场白。解释飞船如何减速，设想一次月球着陆，并展示月球引力如何影响宇航员跳跃。制作英语、简体中文和繁体中文三个版本。
```

逐一审阅分镜脚本，再决定是否批准。播放三个版本中的同一个镜头。你能听出所选风格带来的变化吗？

## 合并两个英语章节

检查每个英语 MP4 是否都有配套的 SRT 和 VTT 文件。如果到第 48 分钟还缺少章节，请查看下方的解决方法。

```text
请运行 engine/recap.py，先用修改后的英语版 science MP4，再用新制作的英语版 cinematic MP4。如果找到多个版本，先问我用哪一个。使用 --output-dir work/recap。打开 work/recap/recap.mp4。
```

## 检查结果

- [ ] 从 00:30 前开始播放，看看两个章节如何衔接。检查故事是否连贯、字幕是否同步、配乐是否盖过旁白。短片应在 01:00 结束。

## 遇到问题时

如果缺少章节，请从[实验 3 英语版](../03-science-engine/README.md)或[实验 4 英语版](../04-cinematic-mission/README.md)下载对应的 MP4、SRT 和 VTT。保留配套文件名，放在 `work/examples/`，告诉 Copilot 使用哪个文件。示例会重复发射场景，请标为时长测试示例。

## 预渲染示例

[MP4](../../docs/media/cinematic.zh-CN.mp4) · [SRT](../../docs/media/cinematic.zh-CN.srt) · [VTT](../../docs/media/cinematic.zh-CN.vtt) · [JSON](../../docs/media/cinematic.zh-CN.json) · [Storyboard](../../content/plans/cinematic.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.zh-CN.jpg" src="../../docs/media/cinematic.zh-CN.mp4"></video>

[Original score / 原创配乐 / 原創配樂](../../docs/media/original-score.wav)

---

[下一个实验](../05-space-life-2046/README.zh-CN.md)
