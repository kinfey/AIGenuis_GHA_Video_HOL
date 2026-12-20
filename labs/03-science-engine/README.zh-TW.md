# 03 · 太空科普：建立影片製作技能

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**20 分鐘 · 建立一個技能，讓 Copilot 等你核准分鏡腳本後再製作影片。**

分鏡腳本會列出每個場景中你會看到和聽到的內容。閱讀 [NASA 的月球知識介紹](https://science.nasa.gov/moon/facts/)，挑一項事實，稍後用來核對初稿。接著請 Copilot 把製作流程儲存為技能。

## 在 Copilot 中傳送以下提示詞

```text
建立 .github/skills/produce-video/SKILL.md，填寫 name 和 description。只要求我提供製作需求。參考資料、專案、語言和風格指示都可省略。如果沒有指定專案，就選擇最符合需求的現有專案。如果支援我的語言，就使用我的語言，否則用英語。只有在我明確要求時才建立新專案。新專案需要簡介和分鏡腳本。更新導演和算繪程式以支援新專案，並在 engine/player.js 中加入動畫。
使用我選定的模型，帶入 --model、--project、--lang、--request 和 --output 執行 engine/director.mjs。如果我提供了參考資料和風格檔案，分別用 --source-notes 和 --style 指定。向我展示專案、語言和六個場景，詢問我的意見。修訂時，用 --revision 指定前一版草稿，用 --feedback 傳入修改意見。翻譯時，用 --revision 指定修訂後的英文 JSON，用 --lang 指定目標語言。每次修訂後都要讓我看過新版，等我明確核准。如果我取消，就停止。
使用 engine/render.py --plan 和 --output-dir 算繪每個核准的檔案，分別存到 work/runs 底下的獨立資料夾。保留先前的影片版本。檢查 MP4 和字幕，再開啟成品。現在只建立技能，不要執行。
```

1. 檢閱已儲存的檔案。在同一個對話中傳送 `/skills reload`，再另外傳送一則 `/skills`。確認清單中有 `produce-video`。不需要提交變更、切換分支或另開工作階段。
2. 傳送：**請使用 produce-video，用英語說明火箭如何抵達月球。請加入這項 NASA 資料：[貼上你選的事實]。** 確認 Copilot 選擇了 `science`。這個專案用程式預先設定了六個場景，每個場景長 5 秒。修改字幕不會改變動畫。
3. 請 Copilot 把引擎關閉後靠慣性滑行的那句旁白說得更清楚。對照參考資料和畫面檢查修訂稿。核准後，聽聽修改過的旁白，並核對相應的字幕。
4. 傳送：**請再次使用 produce-video，用日常用語解釋什麼是軌道。保留第一版影片，並根據修訂後的英文文稿製作英語、簡體中文和繁體中文三個版本。** 先檢閱三個版本的分鏡腳本，再核准製作。

## 檢查結果

- [ ] 比較三支影片中的同一個場景。檢查旁白是否遭截斷、字幕是否清楚易讀。保留修訂後的英語版 MP4 和對應的 SRT 與 VTT 字幕檔，供實作 4 使用。

## 遇到問題時

如果到第 38 分鐘還在算繪，請用下方範例比較。如果清單中沒有這個技能，請檢查技能資料夾的名稱，以及 `SKILL.md` 開頭的 `name` 和 `description`。儲存後重新載入。如果某句旁白太長，請縮短後再檢閱新稿。

## 預先算繪的範例

[MP4](../../docs/media/science.zh-TW.mp4) · [SRT](../../docs/media/science.zh-TW.srt) · [VTT](../../docs/media/science.zh-TW.vtt) · [JSON](../../docs/media/science.zh-TW.json) · [Storyboard](../../content/plans/science.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.zh-TW.jpg" src="../../docs/media/science.zh-TW.mp4"></video>

---

[下一個實作](../04-cinematic-mission/README.zh-TW.md)
