# 02 · 首次发射：试用一条提示词

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**8 分钟 · 不指定工具，看看 Copilot 会如何理解你的需求。**

**会话 2：只用提示词。** 在实验 1 的工作树中发送 `/clear`。确认 `work/model.txt` 仍在，再继续。两次尝试使用相同的 App 模型、模式和权限。不要附加指南、示例或之前的对话。开始计时，只发送下面的请求。

## 在 Copilot 中发送以下提示词

```text
生成一段 30 秒的竖屏动画视频，画面比例为 9:16，以第一人称视角展现火箭从发射到登月的全过程。
```

阅读 Copilot 的说明，观察它如何调用工具。它在找哪些工具？在哪些地方犹豫或向你求助？对照它执行的命令和打开的文件，看看它是制作了视频、编写了代码，还是找到了一个示例。

在工作副本之外记录耗时、工具、分镜审批、旁白、字幕、播放情况、验证步骤和你提供帮助的次数。在追问前停止计时。失败也要记录。

## 检查结果

- [ ] 播放新生成的 MP4。检查画面是否采用驾驶舱视角、是否为竖屏，时长是否为 30 秒。
- [ ] 记下一项你希望 Copilot 在实验 3 中记住的决定。

## 遇到问题时

如果没有能播放的视频，记录首次结果后再发送：

> 请用原始请求、--project baseline、--lang zh-CN 和我选定的模型运行 engine/director.mjs。先让我审核分镜脚本。我批准后，用 engine/render.py --plan 和 --output-dir work/first-attempt 渲染并检查 MP4 和字幕。

如果仍然失败，请在浏览器中播放下方示例。不要把追问或示例计入首次结果。

## 预渲染示例

[MP4](../../docs/media/baseline.zh-CN.mp4) · [SRT](../../docs/media/baseline.zh-CN.srt) · [VTT](../../docs/media/baseline.zh-CN.vtt) · [JSON](../../docs/media/baseline.zh-CN.json) · [Storyboard](../../content/plans/baseline.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-CN.jpg" src="../../docs/media/baseline.zh-CN.mp4"></video>

---

[下一个实验](../03-science-engine/README.zh-CN.md)
