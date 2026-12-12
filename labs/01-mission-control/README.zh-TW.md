# 01 · 任務控制室：準備工作

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [返回總覽](../../README.zh-TW.md)

**10 分鐘 · 製片／環境管理**

## 任務目標

建立可用的影片工作區，認識 App 與模型／本機工具的分工，完成環境檢查。

## 逐步操作

1. **0–2 分鐘｜登入與工作區。** 從 [官方下載頁](https://github.com/features/ai/github-app) 安裝 GitHub Copilot App，開啟並選 **Sign in to GitHub**。完成瀏覽器授權，不把 Token 貼進聊天。已安裝者直接進入下一步。
2. **2–4 分鐘｜連接素材。** 在側欄新增工作階段，選 **Add GitHub repository** 取得本倉庫，或選 **Open local folder** 開啟下載後解壓的資料夾。從倉庫根目錄開始，不能只開 `labs/01-mission-control`。
3. **4–7 分鐘｜讓製作助理盤點。** 貼下方 Prompt。先讀取命令，再批准安裝。macOS 可用 Homebrew，Windows 可用 winget，Linux 可用系統套件管理器；App 必須依偵測到的系統提出方案，不能直接把 macOS 命令貼到 Windows。
4. **7–9 分鐘｜安裝專案依賴。** 讓 App 執行下方配方。Windows 的 Python 請用 `py -3`，虛擬環境直呼 `.venv\Scripts\python.exe`；macOS/Linux 用 `.venv/bin/python`。不需要啟用 shell 的虛擬環境。npm 與 PyPI 已配置 Microsoft 套件代理來源。
5. **9–10 分鐘｜認識團隊控制台。** 辨認聊天區、模型選擇器、權限確認、檔案／變更檢視及內建瀏覽器。用 `node engine/director.mjs --list` 確認 `gemini-4-neon`；沒有權限時明確記錄，改觀摩預製片，不能偷偷換模型卻沿用 Gemini 標籤。

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

不要讓代理直接自動批准整台電腦的所有操作。下載依賴會連線套件服務，SDK 會送出公開分鏡文字，EdgeTTS 會送出旁白文字；不要輸入私人素材、密鑰或未授權聲音。


## 貼到 Copilot App 的 Prompt

```text
你是我們影片工作室的製作助理。請先唯讀檢查目前系統、Python、Node.js、Git、ffmpeg/ffprobe、Chrome 與 Copilot CLI，再提出最少安裝方案。從專案根目錄使用 .npmrc 和 requirements.txt 的 Microsoft 套件源，建立 .venv 並安裝依賴。系統安裝與網路傳輸前先說明，不要顯示憑證。執行 doctor 與 SDK 模型清單，回報 Gemini 4 Neon 是否真的可用；不要假裝通過。
```

## 關鍵步驟截圖

![任務控制室：準備工作](../../docs/assets/screenshots/lab-01.zh-TW.png)

下圖是本工作坊實際產物與檢查頁的瀏覽器截圖，不是模擬的 Copilot App 介面。App 的按鈕位置會隨版本變動；以官方入門文件與本機介面為準。

## 驗收清單

- [ ] doctor 所有本機項目為 true，或清楚標示觀摩模式。
- [ ] 找得到模型選擇器、檔案、權限確認與瀏覽器。
- [ ] 團隊知道：人負責目標與驗收，模型規劃，工具執行。

## 卡關時

找不到 ffmpeg：先重新啟動 App 以載入 PATH。npm 404：確認 registry 結尾為 `/npm/`；PyPI 是 `/pypi/simple`。SDK 未登入：在 App 檢查 GitHub 登入，並讓代理確認 CLI/SDK 的登入狀態。十分鐘仍未就緒就改用網站成品。


---

[下一個實驗](../02-first-launch/README.zh-TW.md)
