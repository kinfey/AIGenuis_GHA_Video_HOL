# AI 视频工作室：从创意到自动化工作流

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

**在 GitHub Copilot App 中制作一部 60 秒的探月科普短片。**

先用一句话提出需求，再创建两个技能，让 Copilot 根据你的反馈编写分镜脚本、录制旁白、制作动画并配上字幕。最后，用 Video Studio 制作一部以 2046 年为背景的喜剧短片。

## 开始之前

请预留 60 分钟，其中包括环境配置时间。你需要一个 GitHub 账号、Copilot 使用权限、网络连接和约 2 GB 的可用磁盘空间。在单独的浏览器中阅读 `main` 分支上的指南或工作坊网站。在实验 1 中选择 **Add from URL**，从 `production-engine` 创建一个工作树。五个实验共用这个工作树，只需安装一次依赖项。

分镜脚本会发送给你选择的模型，旁白文本会发送给 EdgeTTS。请使用公开资料。调用模型可能会消耗你套餐中的额度。如果配置环境超过 10 分钟，请对照下方的示例继续练习。

| # | Lab | 分钟 | 检查结果 |
|---|---|---|---|
| 01 | [环境检查](labs/01-environment-check/README.zh-CN.md) | 10 | 检查工具 |
| 02 | [首次发射：试用一条提示词](labs/02-first-launch/README.zh-CN.md) | 8 | 观察 Copilot 如何工作 |
| 03 | [太空科普：创建视频制作技能](labs/03-science-engine/README.zh-CN.md) | 20 | 审核并翻译分镜脚本 |
| 04 | [用电影镜头讲述探月任务：选择风格](labs/04-cinematic-mission/README.zh-CN.md) | 12 | 合并两个章节 |
| 05 | [地球之外的生活：运行 Video Studio](labs/05-space-life-2046/README.zh-CN.md) | 10 | 运行动态工作流 |

## 你将制作什么

你将把两个各 30 秒的章节合成一部短片，介绍航天器如何抵达月球，以及假设要在月球着陆，过程会是怎样的。Artemis II 是一次飞掠月球的任务。登月情节和 2046 年的故事均为虚构。

Copilot 帮你编写脚本。项目用代码绘制场景，并将旁白与原创配乐混音。技能保存在 `.github/skills/`，视频保存在 `work/`。下方的示例已提前渲染好。

## 预渲染示例

[在浏览器中播放示例](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-CN/#screening)

| MP4 | English | 简体中文 | 繁體中文 |
|---|---|---|---|
| baseline | [MP4](docs/media/baseline.en.mp4) | [MP4](docs/media/baseline.zh-CN.mp4) | [MP4](docs/media/baseline.zh-TW.mp4) |
| science | [MP4](docs/media/science.en.mp4) | [MP4](docs/media/science.zh-CN.mp4) | [MP4](docs/media/science.zh-TW.mp4) |
| cinematic | [MP4](docs/media/cinematic.en.mp4) | [MP4](docs/media/cinematic.zh-CN.mp4) | [MP4](docs/media/cinematic.zh-TW.mp4) |
| future | [MP4](docs/media/future.en.mp4) | [MP4](docs/media/future.zh-CN.mp4) | [MP4](docs/media/future.zh-TW.mp4) |

## License

Original code, teaching text, illustrations and procedural score: [MIT](LICENSE).
Noto subset: SIL OFL, see [OFL.txt](engine/assets/OFL.txt). Dependencies retain their own licenses.
NASA and GitHub names identify referenced products/agencies; no endorsement is implied.
Official product marks retain their owners' rights; see [product-mark sources](docs/assets/brands/SOURCES.md).
