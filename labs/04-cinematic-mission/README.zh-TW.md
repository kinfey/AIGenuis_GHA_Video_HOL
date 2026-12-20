# 04 · 用電影鏡頭呈現探月任務：選擇風格

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**12 分鐘 · 將你的創作偏好寫成可重複使用的指示，再把兩個章節串成一支一分鐘的短片。**

**工作階段 5：選擇風格。** 用 **Current checkout** 建立最後一個工作階段，實作 5 繼續使用它。觀看一小段 [NASA 的 Artemis II 動畫](https://www.youtube.com/watch?v=Ke6XX8FHOHM)，記下你喜歡的一個細節和它出現的時間。若無法播放，請說明自己的偏好，並註明這是你的想法。[實際任務](https://www.nasa.gov/mission/artemis-ii/)是飛掠月球。你的第二章將想像在月球上著陸的情景。

## 在 Copilot 中傳送以下提示詞

```text
建立 .github/skills/reference-style/SKILL.md，填寫 name 和 description。請根據我提供的參考影片，說明你實際看到或聽到的內容。如果無法播放，請我描述自己的觀察。問我喜歡哪些片段、為什麼喜歡，以及想避開哪些內容。將我的選擇整理成指示，供我檢閱。把我核准的指示儲存到 work/style.md。使用專案的原創配樂。不要下載或複製參考影片及其音訊。
```

1. 檢閱檔案。在同一個對話中先傳送 `/skills reload`，再傳送 `/skills`。確認清單中有 `reference-style`。
2. 傳送：**請使用 reference-style 分析這支影片：https://www.youtube.com/watch?v=Ke6XX8FHOHM** 告訴 Copilot 你記下的時間碼和偏好。例如，你可以要求在抵達月球前用一句簡短的旁白，留點時間讓觀眾聽清楚配樂。檢閱並核准 `work/style.md`。
3. 傳送：**請使用 produce-video，依照 work/style.md 的指示製作 cinematic 專案。接續我的 science 章節，不要重複開場白。請用英語、簡體中文和繁體中文說明如何減速、假設要著陸時如何下降，以及月球重力。** 逐一檢閱並核准各個計畫。比較成品和你選擇的風格。
4. 確認兩支英語版 MP4 都有對應的 SRT 和 VTT。到第 48 分鐘若有缺漏，請用下方的備用方案。傳送：**請執行 engine/recap.py，先傳入我修訂後的英語版 science MP4，再傳入新產生的英語版 cinematic MP4，並指定 --output-dir work/recap。開啟 work/recap/recap.mp4。**

## 檢查結果

- [ ] 從 00:30 前開始播放，看看兩個章節如何銜接。確認故事是否連貫、字幕是否同步、配樂是否蓋過旁白。短片應在 01:00 結束。

## 遇到問題時

如果缺少章節，請從[實作 3 英語版](../03-science-engine/README.md)或[實作 4 英語版](../04-cinematic-mission/README.md)下載對應的 MP4、SRT 和 VTT。保留配套檔名，放在 `work/examples/`，告訴 Copilot 使用哪個檔案。範例會重複發射場景，請標為片長測試範例。

## 預先算繪的範例

[MP4](../../docs/media/cinematic.zh-TW.mp4) · [SRT](../../docs/media/cinematic.zh-TW.srt) · [VTT](../../docs/media/cinematic.zh-TW.vtt) · [JSON](../../docs/media/cinematic.zh-TW.json) · [Storyboard](../../content/plans/cinematic.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.zh-TW.jpg" src="../../docs/media/cinematic.zh-TW.mp4"></video>

[Original score / 原创配乐 / 原創配樂](../../docs/media/original-score.wav)

---

[下一個實作](../05-space-life-2046/README.zh-TW.md)
