# 03 · 讓科學上船：三語影片引擎

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回總覽](../../README.zh-TW.md)

**17 分鐘 · 科學編輯／工程師／配音**

## 任務目標

把臨時影片變成可重製引擎：分鏡 → 科學審稿 → 語音 → 動態畫面 → 三語輸出。

## 逐步操作

1. **0–3 分鐘｜科學編輯開工。** 貼下方 Prompt，開啟 `content/plans/science.*.json`。每支六鏡、每鏡五秒。核對動量守恆、橫向入軌、熄火滑行、384,400 km、真空不傳聲、月球重力約 1/6；來源見總覽。月球表面不是零重力。
2. **3–6 分鐘｜SDK 是製作協調層。** 讓 App 執行 `npm run plan -- --project science --lang zh-TW`。打開 `work/plans/` 的草稿與 provenance，逐句審稿。SDK 不直接生成影像，它把模型變成程式可調用的分鏡編輯。沒有工具權限的 SDK 草稿工作階段不能擅自操作電腦。
3. **6–9 分鐘｜檢視製作管線。** 開啟 `engine/director.mjs`、`render.py`、`player.js`。指出 JSON 如何進入 HTML Canvas、Hyperframes 如何依時間 seek、EdgeTTS 如何逐鏡配音、FFmpeg 如何補齊每鏡五秒與混音。不需要逐行閱讀。字幕使用同一份 narration，避免翻譯與聲音不一致。
4. **9–14 分鐘｜製作並本地化。** 先執行下方單語命令，再產生三語；簡中 Xiaoxiao、繁中 HsiaoChen、英文 Aria。若要使用新草稿，先審完，再執行 `--plan work/plans/science.zh-TW.json`。此命令只渲染該草稿語言；其餘語言需分別生成和審稿。
5. **14–17 分鐘｜品質工程師驗收。** 逐語播放開頭與結尾；檢查中文缺字、字幕安全區、旁白被切斷、英語過長。執行 `npm run check`，查閱每支影片同名 JSON 的真實引擎與音軌來源。若三語全量超時，單語現做加三語預製片驗收仍可完成學習任務，但應標記哪些沒有現場重製。

```bash
.venv/bin/python engine/render.py --project science --lang zh-TW
.venv/bin/python engine/render.py --project science --lang all
```

**架構責任**：App 是人的工作台；SDK 是可重複的模型編排；Gemini 負責分鏡／程式協作；Hyperframes 負責畫面；EdgeTTS 負責合成語音；FFmpeg 負責時長、編碼與混音。請勿把免費網路語音端點當作有 SLA 的正式商業服務。


## 貼到 Copilot App 的 Prompt

```text
你是科學編輯與影片工程師。請使用現有 Hyperframes + EdgeTTS + GitHub Copilot SDK 引擎，審查 science 三語分鏡。六鏡各五秒，加入可信天文科普、匹配旁白與字幕，保留時間壓縮和非比例標示。先列科學審查結果，再透過 SDK 用 gemini-4-neon 生成一份繁中草稿，審核後渲染。不得把 Artemis II 寫成登月，不得把軌道或月面說成沒有重力。實際產生三語 MP4、SRT、VTT 與來源 metadata。
```

## 關鍵步驟截圖

![讓科學上船：三語影片引擎](../../docs/assets/screenshots/lab-03.zh-TW.png)

下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。

## 驗收清單

- [ ] 三語影片各 30 秒、540×960，含 H.264 畫面與 AAC 語音。
- [ ] 字幕跟旁白同源；三語字符正確、內容等價。
- [ ] 能解釋六個科學觀念與六個元件的責任。

## 卡關時

EdgeTTS 403：確認使用 requirements.txt 中已驗證的 7.4.2，檢查網路，不繞過服務權限；仍失敗就用預製片並記錄。旁白過長會明確失敗，縮短文字再做，不截句、不塞靜音假裝完成。中文字變方框：確認 engine/assets 的 Noto 子集字型存在。

## 可播放交付物

[MP4](../../docs/media/science.zh-TW.mp4) · [SRT](../../docs/media/science.zh-TW.srt) · [VTT](../../docs/media/science.zh-TW.vtt) · [Metadata](../../docs/media/science.zh-TW.json) · [Storyboard](../../content/plans/science.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.zh-TW.jpg" src="../../docs/media/science.zh-TW.mp4"></video>


---

[下一個實驗](../04-cinematic-mission/README.zh-TW.md)
