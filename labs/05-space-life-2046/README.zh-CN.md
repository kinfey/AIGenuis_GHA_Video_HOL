# 05 · 地球之外的生活：运行 Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**10 分钟 · 使用 Video Studio 的动态工作流预览、修改并渲染一部 30 秒的短片。**

继续使用 **production-engine** 工作树。Video Studio 使用你在实验 1 中选择的 SDK 模型（`work/model.txt`）。本实验用 Video Studio 代替 `produce-video`，不需要实验 3 和 4 的技能。

## 打开 Video Studio

下载 [Video Studio](../../docs/assets/video-studio.zip)，无需解压。将下方的 `PATH_TO_ZIP` 替换为下载文件的完整路径，然后在 Copilot 中发送提示。

```text
打开本地 ZIP 文件 "PATH_TO_ZIP"。确认 video-studio 中只有 extension.mjs、workflow.mjs、server.mjs 和 index.html。说明每个文件的用途，等我查看并批准后再安装或运行。

我批准后，将这四个文件直接解压到当前工作树的 .github/extensions/video-studio/ 下。如果已有版本不同，请先征得我的同意，将原版本备份到 work/ 后再替换。不要修改引擎。

重新加载扩展。确认 video-studio 画布和 video-production 动态工作流已注册，然后在当前会话中打开 Video Studio。不要开始制作视频。
```

只有在你信任此扩展时才批准安装。

## 找到动态工作流

Copilot 动态工作流就在Copilot 刚安装的扩展中。打开 `.github/extensions/video-studio/extension.mjs`，找到 `defineWorkflow()`。它定义了 `video-production` 工作流。文件末尾的 `joinSession()` 会向 Copilot 注册工作流和画布。

打开同一目录下的 `workflow.mjs`，找到 `produce()`。它调用 `engine/director.mjs` 起草分镜脚本，用 `engine/shotlist.py` 生成预览，等你批准后才调用 `engine/render.py`。

你通过画布与工作流交互。`index.html` 显示分镜脚本和操作按钮。`server.mjs` 将你的请求、修改意见和审批决定传给工作流。

选择语言。要复用实验 4 的风格，请在**风格文件**中输入 `work/style.md`，选择**加载风格**。也可以输入其他 `.md` 或 `.txt` 文件相对于项目根目录的路径，或留空。启动前请核对内容。Copilot 会收到故事、参考资料和加载的风格说明。

本例请在**动画**中选择 `future`，将下方提示粘贴到**你的故事**。如果使用自己的故事，请选择**自动匹配**，并在**参考资料**中补充脚本需要的事实。

## 在 Video Studio 中输入

```text
制作一部 30 秒的喜剧短片，讲述 2046 年的生活。开场是一杯在轨道上漂浮的密封咖啡，接着依次展示在月球上跳跃、温室和与地球通话时的延迟。用“晚安，地球。”收尾。请明确说明故事纯属虚构。
```

选择**启动工作流**。在 Copilot 起草分镜脚本时，跟随高亮显示的步骤查看进度。也可以选择聊天框上方的 **Workflows** 查看运行情况。

如果没有匹配的动画，选择**取消**后修改故事，或选择**请 Copilot 添加动画**，允许它修改 `engine/player.js`、`engine/director.mjs` 和 `engine/render.py` 以支持新动画。等 Copilot 确认已在 `engine/animations.json` 中注册后，选择**刷新动画列表**，选中新的 ID 并重新启动。这不代表批准渲染。

在**审核**时播放无声预览，对照六个镜头的时间、标题、旁白和字幕。只有选择**确认并渲染**后，工作流才会将最新版旁白发送给 EdgeTTS 配音。

读完六个镜头，在**你想修改什么？**中输入：

```text
请把开场白改成一个笑话，讲我还没喝上一口，咖啡就飘走了。其他五个镜头保持不变。
```

选择**提交修改意见**，比较两个版本。选择**确认并渲染**来制作视频，或选择**取消**来停止运行，不渲染视频。

批准后，工作流会运行 `engine/render.py` 生成旁白和视频，然后检查成片。画布显示**完成**时，播放 MP4 并打开 SRT 或 VTT 字幕文件。

## 检查结果

- [ ] 听听修改后的台词。确认咖啡在轨道上漂浮，宇航员在月球上跳起后会落回月面。如果换个故事，工作流中的哪些部分还可以复用？

## 遇到问题时

如果无法打开 Video Studio，请确认四个扩展文件直接位于 `.github/extensions/video-studio/` 下，且工作树中有 `engine/shotlist.py`。重新加载扩展。如果模型缺失或不可用，请按实验 1 的步骤选择可用模型，然后刷新画布。

如果无法渲染，请观看下方示例。它的开场和结尾与本次要求不同。

## 预渲染示例

[MP4](../../docs/media/future.zh-CN.mp4) · [SRT](../../docs/media/future.zh-CN.srt) · [VTT](../../docs/media/future.zh-CN.vtt) · [JSON](../../docs/media/future.zh-CN.json) · [Storyboard](../../content/plans/future.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-CN.jpg" src="../../docs/media/future.zh-CN.mp4"></video>

---

[工作坊概览](../../README.zh-CN.md)
