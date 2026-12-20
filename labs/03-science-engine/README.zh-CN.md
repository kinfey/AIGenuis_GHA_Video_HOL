# 03 · 太空科普：创建视频制作技能

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊概览](../../README.zh-CN.md)

**20 分钟 · 创建一个技能，让 Copilot 等你批准分镜脚本后再制作视频。**

**会话 3：创建技能。** 等首次尝试结束，用文件管理器把这次生成的文件、草稿和缓存移到 `video-lab` 之外。保留 `.venv`、`node_modules`、`work/model.txt` 和 `work/setup.html`。检查其他改动，包括新增脚本。先在文件夹外保存想保留的工作，只撤销这次尝试产生的改动。如果无法恢复相同的初始条件，请记下差异。

在同一文件夹中选择 **Current checkout**，新建会话并发送以下请求。

## 在 Copilot 中发送以下提示词

```text
创建 .github/skills/produce-video/SKILL.md，填写 name 和 description。只要求我提供制作需求。参考资料、项目、语言和风格说明均为可选项。如果没指定项目，就选择最符合需求的现有项目。如果支持我的语言，就用我的语言，否则用英语。只有我明确要求时才创建新项目。新项目需要简介和分镜脚本。更新导演和渲染程序以支持新项目，并在 engine/player.js 中添加动画。
使用我选定的模型，带上 --model、--project、--lang、--request 和 --output 运行 engine/director.mjs。如果我提供了参考资料和风格文件，分别用 --source-notes 和 --style 指定。向我展示项目、语言和六个场景，征求我的反馈。修改时，用 --revision 指定上一稿，用 --feedback 传入修改意见。翻译时，用 --revision 指定修改后的英文 JSON，用 --lang 指定目标语言。每次修改后都要向我展示新稿，等待我明确批准。如果我取消，就停止。
用 engine/render.py --plan 和 --output-dir 渲染每个获批的文件，分别存入 work/runs 下的独立文件夹。保留之前的版本。检查 MP4 和字幕，然后打开成片。现在只创建技能，不要运行。
```

查看保存的技能。依次单独发送 `/skills reload` 和 `/skills`，确认列表中有 `produce-video`。重新加载无需提交或新建会话。

**会话 4：重复请求。** 手动新建 **Current checkout** 会话，避免带入创建技能时的对话。用 `/skills` 检查技能，沿用实验 2 的设置并开始计时。只有调用技能的前缀不同。

```text
请使用 produce-video： 生成一段 30 秒的竖屏动画视频，画面比例为 9:16，以第一人称视角展现火箭从发射到登月的全过程。
```

审核分镜脚本，符合要求再批准。首次得到结果或失败时停止计时。在工作副本之外填写两列。正常审批与卡住时提供的帮助分开记录。一次对比只能说明这次的情况。

| 观察项 | 只用提示词 | `produce-video` |
|---|---|---|
| 工具和调用顺序 | | |
| 是否要求审核分镜脚本？ | | |
| 是否有旁白和字幕？ | | |
| 能否播放 30 秒竖屏 MP4？ | | |
| Copilot 验证了什么？ | | |
| 额外干预次数 | | |
| 耗时 | | |

## 复用技能制作科普视频

分镜脚本列出每个场景中你会看到和听到的内容。阅读 [NASA 的月球知识介绍](https://science.nasa.gov/moon/facts/)，选一条事实，稍后用来核对初稿。

1. 发送：**请使用 produce-video，用英语讲解火箭如何抵达月球。请加入这条 NASA 资料：[粘贴你选的事实]。** 确认 Copilot 选择了 `science`。这个项目用代码预设了六个场景，每个场景持续 5 秒。修改字幕不会改变动画。
2. 请 Copilot 把发动机关闭后靠惯性滑行的那句旁白讲得更清楚。对照参考资料和画面检查修改稿。批准后，听听修改后的旁白，并核对相应的字幕。
3. 发送：**请再次使用 produce-video，用日常用语解释什么是轨道。保留第一版成片，并根据修改后的英文文稿制作英语、简体中文和繁体中文三个版本。** 先审阅三个版本的分镜脚本，再批准制作。

## 检查结果

- [ ] 对比三部视频中的同一个场景。检查旁白是否被截断、字幕是否清晰易读。保留修改后的英语版 MP4 及对应的 SRT 和 VTT 字幕文件，供实验 4 使用。

## 遇到问题时

如果到第 38 分钟仍在渲染，请用下方示例进行比较。如果列表中没有这个技能，请检查技能文件夹的名称，以及 `SKILL.md` 顶部的 `name` 和 `description`。保存后重新加载。如果某句旁白太长，请缩短它并审阅新稿。

## 预渲染示例

[MP4](../../docs/media/science.zh-CN.mp4) · [SRT](../../docs/media/science.zh-CN.srt) · [VTT](../../docs/media/science.zh-CN.vtt) · [JSON](../../docs/media/science.zh-CN.json) · [Storyboard](../../content/plans/science.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.zh-CN.jpg" src="../../docs/media/science.zh-CN.mp4"></video>

---

[下一个实验](../04-cinematic-mission/README.zh-CN.md)
