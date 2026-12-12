# 02 · 第一次发射：一个 Prompt

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回总览](../../README.zh-CN.md)

**8 分钟 · 导演／模型协作**

## 任务目标

保留第一次低约束尝试，区分真实视频、代码与文字建议。

## 逐步操作

1. **0–1 分钟｜选导演。** 在模型选择器选 **Gemini 4 Neon**。账号未授权时停止调用并保留原因。
2. **1–3 分钟｜只给创意。** 原样粘贴下面 Prompt，不提前加入科学、字幕或配乐限制。观察模型给的是代码、建议还是可执行计划；只有存在且能播放的 MP4 才是视频。
3. **3–5 分钟｜真正落地。** 若未执行，追问：“请在本项目实际制作 MP4，不只给代码；允许本机程序动画，保存到 work/first-attempt，不声称原生视频生成。”时间不足时执行下方确定性基准。网站 baseline 是该配方产物，不冒充原始 Prompt 的原生生成。
4. **5–7 分钟｜保留证据。** 在 App 打开影片，检查 30 秒、9:16 与第一人称舷窗。保存真实回复和模型名称，用“观察／假设／待核实”记录声音、航程、轨道及降落问题。
5. **7–8 分钟｜评片。** 与 science 预制片对比，提出下一版可验收要求：可信科普、旁白、字幕、三语、可复现。不只说“更好看”。

```bash
.venv/bin/python engine/render.py --project baseline --lang zh-CN
```

其他语言使用 `en` 或 `zh-TW`。第一次 Prompt 按需求保留原文；其余操作和后续 Prompt 已本地化。


## 粘贴到 Copilot App 的 Prompt

```text
生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
```

## 关键步骤截图

![第一次发射：一个 Prompt](../../docs/assets/screenshots/lab-02.zh-CN.png)

下图是本工作坊真实产物与检查页的浏览器截图，不是模拟的 Copilot App 界面。App 按钮位置随版本变化；以官方入门文档和本机界面为准。

## 验收清单

- [ ] 能指出真实 MP4 路径，不只依赖聊天成功描述。
- [ ] 30 秒、9:16、第一人称，标注生成方式。
- [ ] 提出至少两个科学或叙事修正。

## 遇到问题

只有代码：要求代理执行并用 ffprobe 检查。模型不可用或等待超过两分钟：看预制 baseline 并标记此次尝试未完成，不伪造调用记录。

## 可播放交付物

[MP4](../../docs/media/baseline.zh-CN.mp4) · [SRT](../../docs/media/baseline.zh-CN.srt) · [VTT](../../docs/media/baseline.zh-CN.vtt) · [Metadata](../../docs/media/baseline.zh-CN.json) · [Storyboard](../../content/plans/baseline.zh-CN.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-CN.jpg" src="../../docs/media/baseline.zh-CN.mp4"></video>


---

[下一个实验](../03-science-engine/README.zh-CN.md)
