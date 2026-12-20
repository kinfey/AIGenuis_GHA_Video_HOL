# 02 · 首次發射：試用一則提示詞

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**8 分鐘 · 不指定工具，看看 Copilot 會如何解讀你的需求。**

**工作階段 2：只用提示詞。** 在實作 1 的工作樹中傳送 `/clear`。確認 `work/model.txt` 仍在，再繼續。兩次嘗試使用相同的 App 模型、模式和權限。不要附加指南、範例或先前的對話。開始計時，只傳送下方的要求。

## 在 Copilot 中傳送以下提示詞

```text
生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
```

閱讀 Copilot 的說明，觀察它如何呼叫工具。它在找哪些工具？在哪些地方猶豫或向你求助？比對它執行的命令和開啟的檔案，看看它是製作了影片、撰寫了程式碼，還是找到一個範例。

在工作副本之外記錄耗時、工具、分鏡核准、旁白、字幕、播放情況、驗證步驟和你提供協助的次數。在追問前停止計時。失敗也要記錄。

## 檢查結果

- [ ] 播放新產生的 MP4。確認畫面是否採用駕駛艙視角、是否為直式，片長是否為 30 秒。
- [ ] 記下一項你希望 Copilot 在實作 3 中記住的決定。

## 遇到問題時

如果沒有可播放的影片，請記錄首次結果後再傳送：

> 請用原始要求、--project baseline、--lang zh-TW 和我選定的模型執行 engine/director.mjs。先讓我檢閱分鏡腳本。核准後，用 engine/render.py --plan 和 --output-dir work/first-attempt 算繪並檢查 MP4 和字幕。

如果仍然失敗，請在瀏覽器中播放下方範例。不要將追問或範例計入首次結果。

## 預先算繪的範例

[MP4](../../docs/media/baseline.zh-TW.mp4) · [SRT](../../docs/media/baseline.zh-TW.srt) · [VTT](../../docs/media/baseline.zh-TW.vtt) · [JSON](../../docs/media/baseline.zh-TW.json) · [Storyboard](../../content/plans/baseline.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-TW.jpg" src="../../docs/media/baseline.zh-TW.mp4"></video>

---

[下一個實作](../03-science-engine/README.zh-TW.md)
