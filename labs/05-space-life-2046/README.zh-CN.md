# 05 · 2046：太空生活脑洞

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回总览](../../README.zh-CN.md)

**10 分钟 · 编剧／总验收**

## 任务目标

用同一引擎讲述 2046 年太空日常，保持科学边界并完成总交付。

## 逐步操作

1. **0–2 分钟｜开编剧会。** 故事以 2026 为基准，二十年后为 **2046**。粘贴 Prompt，面向家庭做“咖啡不准逃跑”的生活喜剧，不把它当技术预言。
2. **2–4 分钟｜标事实与想象。** 打开 future 三语分镜：月面低重力仍会落地；轨道微重力是另一个场景。地月光程约 1.3 秒为单程、不含网络处理；基地、温室和生活方式为虚构。
3. **4–7 分钟｜最后一片。** SDK 生成 future 草稿、审核后渲染所选语言。对比三语预制片，时间允许再全部重制；回看咖啡、跳跃及场景切换。
4. **7–9 分钟｜制片交付。** 执行 `npm run check`，确认 12 支 MP4、字幕、分镜、来源和课件可打开。检查网站手机竖屏和语言切换。个人改作另存，不覆盖课程基准。
5. **9–10 分钟｜一句话总结。** 每队说“我们不只叫模型做视频，而是建立了＿＿可验收的流程”，给作品命名，列一个仍需真人审核的风险。网页进度只存在本机，不上传。

```bash
npm run plan -- --project future --lang zh-CN
.venv/bin/python engine/render.py --project future --lang zh-CN
npm run check
```

课后延伸不计入一小时：授权素材、改场景、换声音服务、CI 批量渲染。这些不是课堂必做要求。


## 粘贴到 Copilot App 的 Prompt

```text
你是科幻喜剧编剧。以 2026 为起点，为 2046 年太空生活制作 30 秒 9:16 三语短片，用现有 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 流程。六镜各五秒，包含密封咖啡、月球跳跃、温室、通话延迟和地球晚安。明确区分轨道微重力与月面低重力，假想科技标记为科幻，旁白字幕同源，音乐原创。真正输出并检查，不只写方案。
```

## 关键步骤截图

![2046：太空生活脑洞](../../docs/assets/screenshots/lab-05.zh-CN.png)

下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。

## 验收清单

- [ ] 2046 明确是科幻而非保证。
- [ ] 清楚区分月面低重力和轨道微重力。
- [ ] 五站成果、三语素材与总交付清单可打开。

## 遇到问题

故事太长：缩到一个笑点和六个短句，不擅自延长镜头。笑点与科学冲突时标记幻想，不牺牲基本事实。

## 可播放交付物

[MP4](../../docs/media/future.zh-CN.mp4) · [SRT](../../docs/media/future.zh-CN.srt) · [VTT](../../docs/media/future.zh-CN.vtt) · [Metadata](../../docs/media/future.zh-CN.json) · [Storyboard](../../content/plans/future.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-CN.jpg" src="../../docs/media/future.zh-CN.mp4"></video>


---

[返回总览](../../README.zh-CN.md)
