# 02 · 首次发射：试用一条提示词

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**8 分钟 · 不指定工具，看看 Copilot 会如何理解你的需求。**

只发送下面这条提示词。先让 Copilot 自己找办法，再提供帮助。

## 在 Copilot 中发送以下提示词

```text
生成一段 30 秒的竖屏动画视频，画面比例为 9:16，以第一人称视角展现火箭从发射到登月的全过程。
```

阅读 Copilot 的说明，观察它如何调用工具。它在找哪些工具？在哪些地方犹豫或向你求助？对照它执行的命令和打开的文件，看看它是制作了视频、编写了代码，还是找到了一个示例。

## 检查结果

- [ ] 播放新生成的 MP4。检查画面是否采用驾驶舱视角、是否为竖屏，时长是否为 30 秒。
- [ ] 记下一项你希望 Copilot 在实验 3 中记住的决定。

## 遇到问题时

如果没有生成能播放的新视频，请接着发送：

> 请使用项目的 Python 解释器运行 engine/render.py --project baseline --lang zh-CN --output-dir work/first-attempt。打开新生成的 MP4，检查时长和竖屏格式。如果无法完成，请告诉我在哪一步出了问题。

如果仍然失败，请打开下方的本地 MP4，记下现场尝试停在哪一步。

## 预渲染示例

[MP4](../../docs/media/baseline.zh-CN.mp4) · [SRT](../../docs/media/baseline.zh-CN.srt) · [VTT](../../docs/media/baseline.zh-CN.vtt) · [JSON](../../docs/media/baseline.zh-CN.json) · [Storyboard](../../content/plans/baseline.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-CN.jpg" src="../../docs/media/baseline.zh-CN.mp4"></video>

---

[下一个实验](../03-science-engine/README.zh-CN.md)
