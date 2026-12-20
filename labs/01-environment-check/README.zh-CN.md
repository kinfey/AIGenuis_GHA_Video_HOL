# 01 · 环境检查

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**10 分钟 · 开始制作视频前，先检查已安装的工具并选择模型。**

**会话 1：创建工作树。** 在单独的浏览器中阅读指南。`main` 包含指南和示例。你将从 `production-engine` 开始，这个分支包含工具，不含教程。

1. 登录 [GitHub Copilot App](https://github.com/features/ai/github-app)。在输入框下方选择 **Computer**，打开 **Chat** 或仓库菜单。
2. 选择 **Add from URL**，粘贴 `https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git`，等待仓库打开。如果已添加，请直接选择 `AIGenuis_GHA_Video_HOL`。
3. 打开输入框下方的 **Worktree**。在 **Where to work** 中开启 **New worktree**。选择 **Branch**，搜索并选择 `production-engine`，不要选 `main`。如果找不到，请核对仓库网址并联系主持人，确认后再继续。
4. 发送下方提示词之前，确认选择器显示 **Worktree production-engine**。App 会从这个分支创建你的工作分支，因此分支名可能会变化。先查看 `.github/github-app.yml` 和 `environment-check` 技能，再决定是否信任它们。

五个实验都使用这个工作树。需要新会话时，先把笔记保存在工作树之外，再单独发送 [`/clear`](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands)。这会清空对话，保留已安装的工具和文件。不要另建工作树、派生对话或使用 `/spawn`。

## 在 Copilot 中发送以下提示词

```text
运行 environment-check 技能。安装任何东西之前，先在 HTML 查看器中打开 work/setup.html 给我看。问我想安装哪些缺失的工具或组件。
```

1. 阅读报告。**Missing** 表示未找到相应工具。**Needs attention** 表示检查失败或版本不兼容。**Not checked** 表示你还需要验证访问权限。
2. 查看建议执行的命令。只批准你想做的更改，然后让 Copilot 刷新报告。
3. 如果你准备好连接 Copilot，就允许运行模型检查。优先选择 Gemini 4 Neon；如果不可用，请从 SDK 列表中选择其他模型。App 中的模型选择器是独立的。
4. 如需测试旁白，请允许 Copilot 将“The Moon orbits Earth.”发送到 EdgeTTS。在刷新后的报告中查看 **EdgeTTS connectivity**。**Ready** 表示 FFmpeg 检测到了可听的音频，而不仅是安装了软件包。

## 检查结果

- [ ] 打开 `work/model.txt`，确认其中的模型 ID 与你选择的一致。
- [ ] 发送 `/skills`，确认项目技能只有 `environment-check`。如果看到 `produce-video`、工作坊 README 或 `labs/` 文件夹，请检查是否从干净的 `production-engine` 分支开始。

## 遇到问题时

如果模型列表为空，请检查你是否已登录 Copilot CLI。如果到了第 10 分钟仍无法继续，请在余下的实验中对照预渲染示例练习。

---

[下一个实验](../02-first-launch/README.zh-CN.md)
