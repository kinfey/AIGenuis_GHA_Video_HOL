# 04 · 用电影镜头讲述探月任务：选择风格

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**12 分钟 · 将你的创作偏好写成可复用的说明，再把两个章节合成一部一分钟的短片。**

**会话 5：选择风格。** 用 **Current checkout** 新建最后一个会话，实验 5 继续使用它。观看一段 [NASA 的 Artemis II 动画](https://www.youtube.com/watch?v=Ke6XX8FHOHM)，记下你喜欢的一个细节及其出现的时间。如果无法播放，请说明自己的偏好，并标明这是你的想法。[实际任务](https://www.nasa.gov/mission/artemis-ii/)是飞掠月球。你的第二章将设想一次月球着陆。

## 在 Copilot 中发送以下提示词

```text
创建 .github/skills/reference-style/SKILL.md，填写 name 和 description。接收一段参考视频，说明你实际看到或听到了什么。如果无法播放，请让我描述自己的观察。问我喜欢哪些片段、为什么喜欢，以及想避开什么。把我的选择整理成说明供我审阅。将我批准的说明保存到 work/style.md。使用项目的原创配乐。不要下载或复制参考视频及其音频。
```

1. 查看文件。在同一个聊天中先发送 `/skills reload`，再发送 `/skills`。确认列表中有 `reference-style`。
2. 发送：**请使用 reference-style 分析这段视频：https://www.youtube.com/watch?v=Ke6XX8FHOHM** 告诉 Copilot 你记下的时间码和偏好。例如，你可以要求在抵达月球前用一句简短的旁白，留出时间让观众听清配乐。审核并批准 `work/style.md`。
3. 发送：**请使用 produce-video，按照 work/style.md 的说明制作 cinematic 项目。接着我的 science 章节往下讲，不要重复开场白。请用英语、简体中文和繁体中文讲解如何减速、假设着陆时如何下降，以及月球引力。** 逐一审阅并批准各个方案。对照你选择的风格检查成片。
4. 确认两个英语版 MP4 都有配套的 SRT 和 VTT。到第 48 分钟若有缺失，请使用下方的备用方案。发送：**请运行 engine/recap.py，先传入我修改后的英语版 science MP4，再传入新生成的英语版 cinematic MP4，并指定 --output-dir work/recap。打开 work/recap/recap.mp4。**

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
