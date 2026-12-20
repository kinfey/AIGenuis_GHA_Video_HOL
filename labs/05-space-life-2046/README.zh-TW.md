# 05 · 地球以外的生活：執行 Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**10 分鐘 · 用相同的技能製作一個新故事，看看動態工作流程如何協調各項任務。**

**現在加入 Video Studio。** 將 [Video Studio](../../docs/assets/video-studio.zip) 下載到工作副本之外。解壓縮並檢閱四個檔案，再決定是否信任。將 `video-studio` 資料夾複製到 實作 1 工作樹中的 `.github/extensions/`，必要時建立 `extensions`。確認 `.github/extensions/video-studio/extension.mjs` 存在。不要覆寫現有擴充功能。

在工作階段 5 請 Copilot **重新載入擴充功能，確認 video-studio 畫布和 life-beyond-earth 工作流程已註冊，再開啟 Video Studio**。選擇語言，檢閱 `work/style.md`，在畫布中輸入下方的要求。

## 在 Video Studio 中輸入

```text
製作一支 30 秒的喜劇短片，描述 2046 年的生活。開場是一杯在軌道上漂浮的密封咖啡，接著依序呈現在月球上跳躍、溫室，以及和地球通話時的延遲。用「晚安，地球。」收尾。請清楚說明故事純屬虛構。
```

1. 啟動工作流程。導演撰寫分鏡腳本初稿時，跟著反白顯示的步驟查看進度。你也可以選取對話方塊上方的 **Workflows**，查看這次執行的詳細資料。
2. 閱讀六個場景的內容。在畫布中要求把咖啡台詞改得更好笑，選擇**送出修改意見**。比較兩個版本。
3. 選擇**確認並算繪**來製作影片，或選擇**取消**來停止執行，不算繪影片。如果你確認了腳本，請查看算繪和檢查進度，再於畫布中播放影片並開啟字幕檔。

## 檢查結果

- [ ] 聽聽修改後的台詞。確認咖啡在軌道上漂浮，太空人在月球上跳起來後會落回月面。如果換個故事，工作流程中的哪些部分還能重複使用？

## 遇到問題時

如果缺少技能，請回到這份本機存放庫中的實作 3 或 4，重新載入已儲存的技能。解決設定問題後，在畫布中選擇**重新整理**。如果無法使用擴充功能或動態工作流程，請在對話中讓 `produce-video` 使用 `future` 專案和 `work/style.md`。如果無法算繪，請觀看下方的範例。它的開場和結尾與這次的要求不同。

## 預先算繪的範例

[MP4](../../docs/media/future.zh-TW.mp4) · [SRT](../../docs/media/future.zh-TW.srt) · [VTT](../../docs/media/future.zh-TW.vtt) · [JSON](../../docs/media/future.zh-TW.json) · [Storyboard](../../content/plans/future.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-TW.jpg" src="../../docs/media/future.zh-TW.mp4"></video>

---

[工作坊總覽](../../README.zh-TW.md)
