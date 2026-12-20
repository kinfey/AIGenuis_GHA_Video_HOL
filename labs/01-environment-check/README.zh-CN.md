# 01 · 环境检查

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**10 分钟 · 开始制作视频前，先检查已安装的工具并选择模型。**

登录 [GitHub Copilot App](https://github.com/features/ai/github-app)，在本地会话中打开这个仓库。先查看 `.github/github-app.yml` 和 Video Studio 扩展，再决定是否信任它们。该 YAML 文件为 Microsoft Copilot Harness 提供本项目的操作说明。`environment-check` 技能只描述一项任务：检查你的环境。

## 在 Copilot 中发送以下提示词

```text
运行 environment-check 技能。安装任何东西之前，先在 HTML 查看器中打开 work/setup.html 给我看。问我想安装哪些缺失的工具或组件。
```

1. 阅读报告。**Missing** 表示未找到相应工具。**Needs attention** 表示检查失败或版本不兼容。**Not checked** 表示你还需要验证访问权限。
2. 查看建议执行的命令。只批准你想做的更改，然后让 Copilot 刷新报告。
3. 如果你准备好连接 Copilot，就允许运行模型检查。优先选择 Gemini 4 Neon；如果不可用，请从 SDK 列表中选择其他模型。App 中的模型选择器是独立的。
4. 如需测试旁白，请允许 Copilot 将“The Moon orbits Earth.”发送到 EdgeTTS。在刷新后的报告中查看 **EdgeTTS connectivity**。**Ready** 表示 FFmpeg 检测到了可听的音频，而不仅是安装了软件包。
5. 让 Copilot 确认 `video-studio` 画布和 `life-beyond-earth` 动态工作流是否可用。先不要运行它们。

## 检查结果

- [ ] 打开 `work/model.txt`，确认其中的模型 ID 与你选择的一致。

## 遇到问题时

如果模型列表为空，请检查你是否已登录 Copilot CLI。如果到了第 10 分钟仍无法继续，请在余下的实验中对照预渲染示例练习。

---

[下一个实验](../02-first-launch/README.zh-CN.md)
