# 05 · 2046：太空生活腦洞

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回總覽](../../README.zh-TW.md)

**10 分鐘 · 編劇／總驗收**

## 任務目標

用同一引擎講述 2046 年的幽默太空日常，保留科學約束並完成總交付。

## 逐步操作

1. **0–2 分鐘｜編劇室開門。** 以 2026 年為故事基準，二十年後是 **2046**。貼下方 Prompt，把目標觀眾設定為一般家庭，採用「咖啡不准逃跑」的生活喜劇，而非技術預言。
2. **2–4 分鐘｜標記事實與想像。** 開啟 `content/plans/future.*.json`：月面低重力仍會落地；軌道站的微重力是另一個場景。地月光程約 1.3 秒是單程、不含網路處理；基地、溫室和生活方式是假想。不要說二十年後必然實現。
3. **4–7 分鐘｜完成最後一片。** 讓 SDK 生成 future 草稿、審稿，再渲染你選的語言。三語成品可直接比較；時間允許再現場重製全部語言。回看旁白、低重力跳躍與太空咖啡的場景切換。
4. **7–9 分鐘｜製片人交付。** 執行 `npm run check`；確認 12 支 MP4、字幕、分鏡、來源與簡報連結可開啟。開啟網站，檢查手機直式畫面與語言切換。若是個人分支作品，應另存，不覆寫課程示範。
5. **9–10 分鐘｜一句話回顧。** 每隊說明：「我們不只叫模型做影片，而是建立了＿＿可驗收的製作流程。」給作品一個標題，並列一個仍需真人審核的風險。將勾選進度清單保存於瀏覽器；它是本機紀錄，不會上傳。

```bash
npm run plan -- --project future --lang zh-TW
.venv/bin/python engine/render.py --project future --lang zh-TW
npm run check
```

課後延伸（不計入 60 分鐘）：加入真實授權素材、改寫場景、替換聲音供應商、以 CI 批次渲染。不能把這些延伸列為一小時必做要求。


## 貼到 Copilot App 的 Prompt

```text
你是科幻喜劇編劇。以 2026 年為起點，為 2046 年太空生活製作 30 秒 9:16 三語短片，使用現有 Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK 流程。六鏡各五秒，包含密封咖啡、月球跳躍、溫室、地月通話延遲與地球晚安。明確區分軌道微重力與月面低重力，將假想技術標成科幻，旁白與字幕同源，音樂使用原創。真正輸出影片並檢查，不只寫企劃。
```

## 關鍵步驟截圖

![2046：太空生活腦洞](../../docs/assets/screenshots/lab-05.zh-TW.png)

下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。

## 驗收清單

- [ ] 2046 被標記為科幻，不是未來保證。
- [ ] 觀眾能分清月球低重力與軌道微重力。
- [ ] 五站學習成果、三語素材與總交付清單都能開啟。

## 卡關時

故事塞不進 30 秒：縮成一個笑點、六個短句，不延長鏡頭掩蓋問題。科學與幽默衝突時，保留笑點但標記幻想；不要犧牲基本科學事實。

## 可播放交付物

[MP4](../../docs/media/future.zh-TW.mp4) · [SRT](../../docs/media/future.zh-TW.srt) · [VTT](../../docs/media/future.zh-TW.vtt) · [Metadata](../../docs/media/future.zh-TW.json) · [Storyboard](../../content/plans/future.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.zh-TW.jpg" src="../../docs/media/future.zh-TW.mp4"></video>


---

[返回總覽](../../README.zh-TW.md)
