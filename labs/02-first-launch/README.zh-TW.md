# 02 · 第一次發射：一個 Prompt

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回總覽](../../README.zh-TW.md)

**8 分鐘 · 導演／模型協作**

## 任務目標

保留第一次低約束嘗試，判斷模型到底交付了影片、程式碼，還是只給出文字。

## 逐步操作

1. **0–1 分鐘｜選導演。** 在 App 的模型選擇器選 **Gemini 4 Neon**；有些帳號需先開啟模型權限。找不到時停止本次模型呼叫，保留原因。
2. **1–3 分鐘｜只給創意。** 逐字貼下方原始 Prompt，不先加入科學、字幕或音樂限制。觀察回覆：模型可能產生程式碼、建議或可執行計畫；只有實際存在且能播放的 MP4 才算影片。
3. **3–5 分鐘｜讓第一版落地。** 若模型沒有執行，追問：「請在本專案實際製作 MP4，不要只給程式碼；允許使用本機程式動畫，儲存到 work/first-attempt，不要聲稱是原生影片模型。」若時間不足，讓 App 執行下方確定性基準配方；網站的 baseline 是此配方產物，不冒充原始 Prompt 的原生生成結果。
4. **5–7 分鐘｜留證據。** 在 App 內開啟輸出影片，檢查 30 秒、9:16、第一人稱舷窗視角。保留實際回覆與模型名稱；用「觀察／假設／待查證」三欄記下聲音、飛行時間、軌道、登月問題。
5. **7–8 分鐘｜導演評片。** 比較第一版與 science 預製片。提出下一版製作需求：可信科普、旁白、字幕、三語、可重製。不是只說「更好看」。

```bash
.venv/bin/python engine/render.py --project baseline --lang zh-TW
```

英文或簡中學員將 `--lang` 換成 `en` 或 `zh-CN`。第一次原始 Prompt 依要求保留原文；本頁其餘指示與後續改寫 Prompt 已本地化。


## 貼到 Copilot App 的 Prompt

```text
生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
```

## 關鍵步驟截圖

![第一次發射：一個 Prompt](../../docs/assets/screenshots/lab-02.zh-TW.png)

下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。

## 驗收清單

- [ ] 能指出 MP4 的真實路徑，而非只看聊天裡的成功描述。
- [ ] 確實是 30 秒、9:16、第一人稱；保留生成方式標籤。
- [ ] 列出至少兩個要修正的科學／敘事問題。

## 卡關時

沒有影片輸出：要求代理實際執行渲染並用 ffprobe 驗證。模型不可用或等待超過兩分鐘：播放 baseline 預製版，將此次嘗試註記為未完成，不捏造模型生成紀錄。

## 可播放交付物

[MP4](../../docs/media/baseline.zh-TW.mp4) · [SRT](../../docs/media/baseline.zh-TW.srt) · [VTT](../../docs/media/baseline.zh-TW.vtt) · [Metadata](../../docs/media/baseline.zh-TW.json) · [Storyboard](../../content/plans/baseline.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.zh-TW.jpg" src="../../docs/media/baseline.zh-TW.mp4"></video>


---

[下一個實驗](../03-science-engine/README.zh-TW.md)
