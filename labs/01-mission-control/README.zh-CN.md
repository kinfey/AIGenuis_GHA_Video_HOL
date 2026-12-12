# 01 · 任务控制室：准备工作

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回总览](../../README.zh-CN.md)

**10 分钟 · 制片／环境管理**

## 任务目标

建立可用的视频工作区，理解 App、模型和本机工具的分工，完成环境检查。

## 逐步操作

1. **0–2 分钟｜登录。** 从 [官方下载页](https://github.com/features/ai/github-app) 安装 GitHub Copilot App，选择 **Sign in to GitHub** 完成浏览器授权，不把 Token 粘贴到对话。已安装则直接继续。
2. **2–4 分钟｜连接仓库。** 在侧栏新增会话，通过 **Add GitHub repository** 获取本仓库，或用 **Open local folder** 打开解压的文件夹。必须从仓库根目录开始，不能仅打开本实验子目录。
3. **4–7 分钟｜盘点工具。** 粘贴下面 Prompt，先审查命令再批准。macOS 可用 Homebrew，Windows 可用 winget，Linux 使用系统包管理器；代理必须按真实系统提出方案，不可照搬其他系统命令。
4. **7–9 分钟｜安装项目依赖。** 让 App 执行以下配方。Windows 用 `py -3` 和 `.venv\Scripts\python.exe`；macOS/Linux 用 `.venv/bin/python`。无需激活 shell 虚拟环境。npm 和 PyPI 已配置 Microsoft 包代理。
5. **9–10 分钟｜认识工作台。** 找到聊天区、模型选择、权限确认、文件／变更及内置浏览器。通过 SDK 模型列表确认 `gemini-4-neon`。不可用就明确记录并播放预制成品，不暗中替换模型。

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

不要自动批准整台电脑的全部操作。下载依赖会连接包服务，SDK 会发送公开分镜，EdgeTTS 会发送旁白文字；不输入私人素材、密钥或未经授权的声音。


## 粘贴到 Copilot App 的 Prompt

```text
你是视频工作室的制作助理。先只读检查系统、Python、Node.js、Git、ffmpeg/ffprobe、Chrome 和 Copilot CLI，再提出最小安装方案。从项目根目录使用 .npmrc 与 requirements.txt 的 Microsoft 源建立 .venv 并安装依赖。系统安装和网络传输前说明，不显示凭证。执行 doctor 和 SDK 模型列表，报告 Gemini 4 Neon 是否真实可用，不假装通过。
```

## 关键步骤截图

![任务控制室：准备工作](../../docs/assets/screenshots/lab-01.zh-CN.png)

下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。

## 验收清单

- [ ] doctor 本机项目全部 true，或明确标注观摩模式。
- [ ] 找到模型、文件、权限确认和浏览器。
- [ ] 理解人定目标并验收、模型规划、工具执行。

## 遇到问题

ffmpeg 不可见：重启 App 加载 PATH。npm 404：源路径应以 `/npm/` 结尾；PyPI 用 `/pypi/simple`。SDK 登录失败：检查 App GitHub 登录和 CLI/SDK 状态。十分钟未就绪则观摩网站成品。


---

[下一个实验](../02-first-launch/README.zh-CN.md)
