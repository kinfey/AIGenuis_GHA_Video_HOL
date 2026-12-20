# 02 · 首次發射：試用一則提示詞

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**8 分鐘 · 不指定工具，看看 Copilot 會如何解讀你的需求。**

只傳送下面這則提示詞。先讓 Copilot 自己找出做法，再提供協助。

## 在 Copilot 中傳送以下提示詞

```text
生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
```

閱讀 Copilot 的說明，觀察它如何呼叫工具。它在找哪些工具？在哪些地方猶豫或向你求助？比對它執行的命令和開啟的檔案，看看它是製作了影片、撰寫了程式碼，還是找到一個範例。

## 檢查結果

- [ ] 播放新產生的 MP4。確認畫面是否採用駕駛艙視角、是否為直式，片長是否為 30 秒。
- [ ] 記下一項你希望 Copilot 在實作 3 中記住的決定。

## 遇到問題時

如果沒有產生可以播放的新影片，請接著傳送：

> 請用專案的 Python 直譯器執行 engine/render.py --project baseline --lang zh-TW --output-dir work/first-attempt。開啟新產生的 MP4，檢查片長和直式格式。如果無法完成，請告訴我哪個步驟出了問題。

如果還是失敗，請開啟下方的本機 MP4，記下這次實作停在哪個步驟。

## 預先算繪的範例

[MP4](../../docs/media/baseline.zh-TW.mp4) · [SRT](../../docs/media/baseline.zh-TW.srt) · [VTT](../../docs/media/baseline.zh-TW.vtt) · [JSON](../../docs/media/baseline.zh-TW.json) · [Storyboard](../../content/plans/baseline.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-TW.jpg" src="../../docs/media/baseline.zh-TW.mp4"></video>

---

[下一個實作](../03-science-engine/README.zh-TW.md)
