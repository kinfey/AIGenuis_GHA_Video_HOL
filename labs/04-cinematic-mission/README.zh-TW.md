# 04 · 電影感任務：借鑑 NASA

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回總覽](../../README.zh-TW.md)

**15 分鐘 · 美術指導／音樂／剪輯**

## 任務目標

做有節奏與音樂的原創登月短片，學會把參考影片拆成可操作的美術語言。

## 逐步操作

1. **0–3 分鐘｜看懂參考。** 在 App 內建瀏覽器開啟 [NASA 參考片](https://www.youtube.com/watch?v=Ke6XX8FHOHM)。其標題是 *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*；它呈現繞月與返航，不是登月。若無法播放，僅根據已核對標題與官方任務資料討論，不能聲稱看過鏡頭或聽過配樂。
2. **3–5 分鐘｜建立風格簡報。** 由學員觀看後填：時間碼、鏡頭尺度、任務章節、字幕留白、音樂強弱。只能記錄實際觀察。接著選用本工作坊的「任務章節／冷色 HUD／安靜滑行／抵達留白」作為獨立創作方向，不宣稱精確還原 NASA 原片。
3. **5–8 分鐘｜明確權利與範圍。** 貼下方 Prompt。保留「虛構登月」與「非 NASA 官方」標籤。配樂由 `engine/render.py::score` 以正弦波、和弦與琶音自行合成，不下載 NASA 音軌，不複製其旋律。若改用外部音樂，先記錄作品、作者、授權及來源，未授權不得發佈。
4. **8–12 分鐘｜重新製作。** 先讓 SDK 生成 cinematic 草稿並審稿；再執行下方三語配方。電影版在 10–15 秒降低原創配樂音量，旁白保持清晰；這是敘事配樂，不是宇宙中的聲音。檢視旁白與配樂的混音圖，不用全片最大音量。
5. **12–15 分鐘｜A/B 評片。** 在同一語言依序播放 science 與 cinematic。從章節、節奏、鏡頭、文字、音樂五項說出具體差異，而不是給「更有感覺」的空泛評語。保存 style brief，記錄參考片是否真的看過。

```bash
npm run plan -- --project cinematic --lang zh-TW
.venv/bin/python engine/render.py --project cinematic --lang all
```

**已確認與未確認**：製作本倉庫時已核對 NASA oEmbed 標題與作者及官方媒體規範；未聲稱完成原片逐鏡或聽覺分析。本倉庫沒有其影像或音訊副本。


## 貼到 Copilot App 的 Prompt

```text
參考 NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM 的任務動畫方向，使用 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 重新製作三語 9:16 假想登月影片。先確認能否實際觀看並聆聽；不能就明說，不要編造分析。將可觀察的章節、節奏、鏡頭、留白轉成獨立的 style brief，別逐鏡複製。使用本專案原創配樂，不能擷取或複製原片音樂。Artemis II 是繞月，不是登月。輸出三語影片及音樂來源。
```

## 關鍵步驟截圖

![電影感任務：借鑑 NASA](../../docs/assets/screenshots/lab-04.zh-TW.png)

下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。

## 驗收清單

- [ ] 沒有 NASA 原片音軌、畫面、標誌或誤導背書。
- [ ] 三語電影版都有原創配樂，旁白仍清楚。
- [ ] style brief 區分實際觀察、已確認資料及原創設計。

## 卡關時

YouTube 不可用：只使用標題、官方任務資料與本專案獨立風格，不假裝看過。音樂蓋過旁白：降低 score 混音增益後重製；不可只提高總音量。渲染等候時用 A/B 預製片做評片。

## 可播放交付物

[MP4](../../docs/media/cinematic.zh-TW.mp4) · [SRT](../../docs/media/cinematic.zh-TW.srt) · [VTT](../../docs/media/cinematic.zh-TW.vtt) · [Metadata](../../docs/media/cinematic.zh-TW.json) · [Storyboard](../../content/plans/cinematic.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.zh-TW.jpg" src="../../docs/media/cinematic.zh-TW.mp4"></video>

[Original score / 原創配樂 / 原创配乐](../../docs/media/original-score.wav)


---

[下一個實驗](../05-space-life-2046/README.zh-TW.md)
