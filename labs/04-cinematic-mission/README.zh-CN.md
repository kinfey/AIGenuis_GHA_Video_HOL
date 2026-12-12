# 04 · 电影感任务：借鉴 NASA

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回总览](../../README.zh-CN.md)

**15 分钟 · 美术指导／音乐／剪辑**

## 任务目标

用可操作的美术语言借鉴参考，制作原创配乐与电影感登月短片。

## 逐步操作

1. **0–3 分钟｜看参考。** 在 App 浏览器打开 [NASA 参考片](https://www.youtube.com/watch?v=Ke6XX8FHOHM)。标题是 *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*，内容主题是绕月与返航，不是登月。不能播放时只根据核实的标题和任务资料讨论，不假装看过镜头或听过音乐。
2. **3–5 分钟｜写风格简报。** 学员实际观看后记录时间码、镜头尺度、任务章节、字幕留白和音乐强弱。只写真实观察。本项目独立选择“任务章节／冷色 HUD／安静滑行／抵达留白”，不声称精确重现原片。
3. **5–8 分钟｜权利检查。** 粘贴 Prompt，保留“虚构登月／非 NASA 官方”。配乐由 `engine/render.py::score` 自行合成正弦波、和弦与琶音，不下载原音轨，不复制旋律。外部音乐须先记录作品、作者、许可和来源。
4. **8–12 分钟｜重新制作。** 先用 SDK 生成 cinematic 草稿、审稿，再执行三语命令。电影版在 10–15 秒降低原创配乐，旁白保持清晰。音乐是叙事声音，不是真空中的现场声。
5. **12–15 分钟｜A/B 评片。** 同语言对比 science 和 cinematic，从章节、节奏、镜头、文字、音乐五项说具体差异。保存 style brief，并记录参考片是否真正观看。

```bash
npm run plan -- --project cinematic --lang zh-CN
.venv/bin/python engine/render.py --project cinematic --lang all
```

**证据边界**：本仓库制作时核实了 NASA oEmbed 标题、作者及官方媒体规范，未声称逐镜或听觉分析原片；仓库没有原片影音副本。


## 粘贴到 Copilot App 的 Prompt

```text
参考 NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM 的任务动画方向，用 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 制作三语 9:16 虚构登月片。先确认能否实际观看和聆听，不能就明说，不编造分析。把实际可观察的章节、节奏、镜头、留白写成独立 style brief，不逐镜复制。用项目原创配乐，不提取或复制原片音乐。Artemis II 是绕月不是登月。实际输出影片和音乐来源。
```

## 关键步骤截图

![电影感任务：借鉴 NASA](../../docs/assets/screenshots/lab-04.zh-CN.png)

下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。

## 验收清单

- [ ] 未使用原片音轨、画面、标志或暗示官方背书。
- [ ] 三语均有原创配乐且旁白清晰。
- [ ] 风格简报区分观察、已确认资料和原创设计。

## 遇到问题

YouTube 不可用：仅依标题、官方任务资料和独立创作方向继续。音乐盖旁白：降低配乐增益重新混音，不仅提高总音量。等待渲染时可用预制片评片。

## 可播放交付物

[MP4](../../docs/media/cinematic.zh-CN.mp4) · [SRT](../../docs/media/cinematic.zh-CN.srt) · [VTT](../../docs/media/cinematic.zh-CN.vtt) · [Metadata](../../docs/media/cinematic.zh-CN.json) · [Storyboard](../../content/plans/cinematic.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.zh-CN.jpg" src="../../docs/media/cinematic.zh-CN.mp4"></video>

[Original score / 原創配樂 / 原创配乐](../../docs/media/original-score.wav)


---

[下一个实验](../05-space-life-2046/README.zh-CN.md)
