# 05 · 地球之外的生活：运行 Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**10 分钟 · 用相同的技能制作一个新故事，看看动态工作流如何协调各项任务。**

**现在添加 Video Studio。** 将 [Video Studio](../../docs/assets/video-studio.zip) 下载到工作副本之外。解压并查看四个文件，再决定是否信任它们。把 `video-studio` 文件夹复制到 实验 1 工作树中的 `.github/extensions/`，必要时创建 `extensions`。确认 `.github/extensions/video-studio/extension.mjs` 存在。不要覆盖已有扩展。

在会话 5 中请 Copilot **重新加载扩展，确认 video-studio 画布和 life-beyond-earth 工作流已注册，再打开 Video Studio**。选择语言，查看 `work/style.md`，在画布中输入下面的请求。

## 在 Video Studio 中输入

```text
制作一部 30 秒的喜剧短片，讲述 2046 年的生活。开场是一杯在轨道上漂浮的密封咖啡，接着依次展示在月球上跳跃、温室和与地球通话时的延迟。用“晚安，地球。”收尾。请明确说明故事纯属虚构。
```

1. 启动工作流。导演起草分镜脚本时，跟着高亮显示的步骤查看进度。你也可以选择聊天框上方的 **Workflows**，查看本次运行的详情。
2. 阅读六个场景的内容。在画布中要求把咖啡台词改得更好笑，选择**提交修改意见**。比较两个版本。
3. 选择**确认并渲染**来制作视频，或选择**取消**来停止运行，不渲染视频。如果你确认了脚本，请查看渲染和检查进度，然后在画布中播放视频并打开字幕文件。

## 检查结果

- [ ] 听听修改后的台词。确认咖啡在轨道上漂浮，宇航员在月球上跳起后会落回月面。如果换个故事，工作流中的哪些部分还可以复用？

## 遇到问题时

如果缺少技能，请回到当前仓库工作副本中的实验 3 或 4，重新加载已保存的技能。解决设置问题后，在画布中选择**刷新**。如果扩展或动态工作流不可用，请在聊天中让 `produce-video` 使用 `future` 项目和 `work/style.md`。如果无法渲染，请观看下方的示例。它的开场和结尾与本次要求不同。

## 预渲染示例

[MP4](../../docs/media/future.zh-CN.mp4) · [SRT](../../docs/media/future.zh-CN.srt) · [VTT](../../docs/media/future.zh-CN.vtt) · [JSON](../../docs/media/future.zh-CN.json) · [Storyboard](../../content/plans/future.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-CN.jpg" src="../../docs/media/future.zh-CN.mp4"></video>

---

[工作坊概览](../../README.zh-CN.md)
