# 03 · 让科学上船：三语视频引擎

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回总览](../../README.zh-CN.md)

**17 分钟 · 科学编辑／工程师／配音**

## 任务目标

建立分镜、科学审稿、语音、动画与三语输出的可复现引擎。

## 逐步操作

1. **0–3 分钟｜科学审稿。** 打开 `content/plans/science.*.json`，六镜各五秒。核对动量守恒、横向入轨、熄火滑行、平均 384,400 km、真空不传声、月球重力约 1/6。月面不是零重力，来源见总览。
2. **3–6 分钟｜SDK 编排。** 让 App 执行 `npm run plan -- --project science --lang zh-CN`，打开 `work/plans/` 的真实草稿与 provenance，逐句审核。SDK 是可调用的分镜编辑，不生成影像；草稿会话禁用工具，不能擅自操作电脑。
3. **6–9 分钟｜查看流水线。** 打开 `director.mjs`、`render.py`、`player.js`，说明 JSON → HTML Canvas → Hyperframes 时间 seek → EdgeTTS 逐镜配音 → FFmpeg 五秒对齐与混音。不必逐行学代码；旁白和字幕使用同一文本源。
4. **9–14 分钟｜渲染和本地化。** 先单语，再执行下方三语配方。简中 Xiaoxiao、繁中 HsiaoChen、英文 Aria。若使用新草稿，审核后执行 `--plan work/plans/science.zh-CN.json`；其他语言须分别生成并审稿。
5. **14–17 分钟｜质检。** 每种语言播放开头和结尾，检查缺字、安全区、旁白截断、英文过长。执行 `npm run check`，查看影片同名 JSON 的引擎和声音来源。三语渲染超时则单语现场制作加三语预制片验收，明确哪些没有现场重制。

```bash
.venv/bin/python engine/render.py --project science --lang zh-CN
.venv/bin/python engine/render.py --project science --lang all
```

**责任分工**：App 是人的工作台；SDK 是模型编排；Gemini 负责分镜与代码协作；Hyperframes 负责画面；EdgeTTS 负责合成语音；FFmpeg 负责时长、编码和混音。免费语音网络端点不等于有 SLA 的商业服务。


## 粘贴到 Copilot App 的 Prompt

```text
你是科学编辑与视频工程师。使用现有 Hyperframes + EdgeTTS + GitHub Copilot SDK 引擎审核 science 三语分镜：六镜各五秒，可信天文科普，匹配旁白字幕，保留时间压缩与非比例标示。先列审核结果，再通过 SDK 使用 gemini-4-neon 生成简中草稿，审核后渲染。不能把 Artemis II 写成登月，不能说月面或轨道没有引力。实际交付三语 MP4、SRT、VTT 和来源 metadata。
```

## 关键步骤截图

![让科学上船：三语视频引擎](../../docs/assets/screenshots/lab-03.zh-CN.png)

下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。

## 验收清单

- [ ] 三语均为 30 秒、540×960、H.264 与 AAC。
- [ ] 旁白字幕同源，三语正确且等价。
- [ ] 说清六个科学概念和六个组件分工。

## 遇到问题

EdgeTTS 403：确认安装已验证的 7.4.2 并检查网络，不绕过权限；仍失败就用预制片并记录。旁白太长会明确失败，应缩短文字，不截断或伪造静音。中文方框：检查 engine/assets 的 Noto 字体。

## 可播放交付物

[MP4](../../docs/media/science.zh-CN.mp4) · [SRT](../../docs/media/science.zh-CN.srt) · [VTT](../../docs/media/science.zh-CN.vtt) · [Metadata](../../docs/media/science.zh-CN.json) · [Storyboard](../../content/plans/science.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.zh-CN.jpg" src="../../docs/media/science.zh-CN.mp4"></video>


---

[下一个实验](../04-cinematic-mission/README.zh-CN.md)
