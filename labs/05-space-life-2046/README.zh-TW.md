# 05 · 地球以外的生活：執行 Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**10 分鐘 · 使用 Video Studio 的動態工作流程預覽、修改並算繪一部 30 秒的短片。**

繼續使用 **production-engine** 工作樹。Video Studio 使用你在實作 1 選取的 SDK 模型（`work/model.txt`）。本實作用 Video Studio 取代 `produce-video`，不需要實作 3 和 4 的技能。

## 開啟 Video Studio

下載 [Video Studio](../../docs/assets/video-studio.zip)，不必解壓縮。將下方的 `PATH_TO_ZIP` 替換為下載檔案的完整路徑，然後在 Copilot 中傳送提示。

```text
開啟本機 ZIP 檔案 "PATH_TO_ZIP"。確認 video-studio 中只有 extension.mjs、workflow.mjs、server.mjs 和 index.html。說明每個檔案的用途，等我檢閱並核准後再安裝或執行。

我核准後，將這四個檔案直接解壓縮到目前工作樹的 .github/extensions/video-studio/ 下。若已有的版本不同，請先徵得我的同意，將原版本備份到 work/ 後再取代。不要修改引擎。

重新載入擴充功能。確認 video-studio 畫布和 video-production 動態工作流程已註冊，然後在目前的工作階段中開啟 Video Studio。不要開始製作影片。
```

只有在你信任此擴充功能時才核准安裝。

## 找出動態工作流程

Copilot 動態工作流程就在Copilot 剛安裝的擴充功能中。開啟 `.github/extensions/video-studio/extension.mjs`，找到 `defineWorkflow()`。它定義了 `video-production` 工作流程。檔案結尾的 `joinSession()` 會向 Copilot 註冊工作流程和畫布。

開啟同一個目錄下的 `workflow.mjs`，找到 `produce()`。它呼叫 `engine/director.mjs` 撰寫分鏡腳本，用 `engine/shotlist.py` 產生預覽，等你核准後才呼叫 `engine/render.py`。

你透過畫布與工作流程互動。`index.html` 顯示分鏡腳本和操作按鈕。`server.mjs` 將你的要求、修改意見和審閱決定傳給工作流程。

選擇語言。若要沿用實作 4 的風格，請在**風格檔案**輸入 `work/style.md`，選取**載入風格**。也可以輸入其他 `.md` 或 `.txt` 檔案相對於專案根目錄的路徑，或留空。啟動前請核對內容。Copilot 會收到故事、參考資料和載入的風格指示。

本例請在**動畫**選取 `future`，將下方提示貼到**你的故事**。若使用自己的故事，請選取**自動比對**，並在**參考資料**補充腳本需要的事實。

## 在 Video Studio 中輸入

```text
製作一支 30 秒的喜劇短片，描述 2046 年的生活。開場是一杯在軌道上漂浮的密封咖啡，接著依序呈現在月球上跳躍、溫室，以及和地球通話時的延遲。用「晚安，地球。」收尾。請清楚說明故事純屬虛構。
```

選取**啟動工作流程**。在 Copilot 撰寫分鏡腳本初稿時，跟著反白顯示的步驟查看進度。也可以選取對話方塊上方的 **Workflows** 查看執行情況。

如果沒有符合的動畫，選取**取消**後修改故事，或選取**請 Copilot 加入動畫**，允許它修改 `engine/player.js`、`engine/director.mjs` 和 `engine/render.py` 以支援新動畫。等 Copilot 確認已在 `engine/animations.json` 中註冊後，選取**重新整理動畫清單**，選取新的 ID 並重新啟動。這不代表核准算繪。

在**審閱**時播放無聲預覽，對照六個鏡頭的時間、標題、旁白和字幕。只有選取**確認並算繪**後，工作流程才會將最新版旁白傳給 EdgeTTS 配音。

讀完六個鏡頭，在**你想修改什麼？**中輸入：

```text
請把開場白改成一個笑話，講我還沒喝上一口，咖啡就飄走了。其他五個鏡頭保持不變。
```

選取**送出修改意見**，比較兩個版本。選取**確認並算繪**來製作影片，或選取**取消**來停止執行，不算繪影片。

核准後，工作流程會執行 `engine/render.py` 產生旁白和影片，然後檢查成品。畫布顯示**完成**時，播放 MP4 並開啟 SRT 或 VTT 字幕檔。

## 檢查結果

- [ ] 聽聽修改後的台詞。確認咖啡在軌道上漂浮，太空人在月球上跳起來後會落回月面。如果換個故事，工作流程中的哪些部分還能重複使用？

## 遇到問題時

如果無法開啟 Video Studio，請確認四個擴充功能檔案直接位於 `.github/extensions/video-studio/` 下，且工作樹中有 `engine/shotlist.py`。重新載入擴充功能。若模型遺失或無法使用，請依實作 1 的步驟選取可用模型，再重新整理畫布。

如果無法算繪，請觀看下方範例。它的開場和結尾與這次的要求不同。

## 預先算繪的範例

[MP4](../../docs/media/future.zh-TW.mp4) · [SRT](../../docs/media/future.zh-TW.srt) · [VTT](../../docs/media/future.zh-TW.vtt) · [JSON](../../docs/media/future.zh-TW.json) · [Storyboard](../../content/plans/future.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-TW.jpg" src="../../docs/media/future.zh-TW.mp4"></video>

---

[工作坊總覽](../../README.zh-TW.md)
