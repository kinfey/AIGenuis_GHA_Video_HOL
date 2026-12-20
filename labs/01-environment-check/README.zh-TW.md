# 01 · 環境檢查

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**10 分鐘 · 開始製作影片前，先確認已安裝哪些工具，並選擇模型。**

登入 [GitHub Copilot App](https://github.com/features/ai/github-app)，在本機工作階段中開啟這個存放庫。先檢閱 `.github/github-app.yml` 和 Video Studio 擴充功能，再決定是否信任它們。這份 YAML 檔案提供 Microsoft Copilot Harness 在此專案中使用的指示。`environment-check` 技能只說明一項任務：檢查你的環境設定。

## 在 Copilot 中傳送以下提示詞

```text
執行 environment-check 技能。安裝任何項目之前，先在 HTML 檢視器中開啟 work/setup.html 給我看。問我想安裝哪些缺少的項目。
```

1. 閱讀報告。**Missing** 表示找不到該工具。**Needs attention** 表示檢查失敗或版本不相容。**Not checked** 表示你還需要確認存取權限。
2. 檢視建議執行的命令。只核准你想做的變更，再請 Copilot 更新報告。
3. 如果你準備好連線到 Copilot，就允許執行模型檢查。請優先選擇 Gemini 4 Neon；如果無法使用，請從 SDK 清單中選擇其他模型。App 內的模型選擇器是獨立的。
4. 若要測試旁白，請允許 Copilot 將「The Moon orbits Earth.」傳送至 EdgeTTS。在更新後的報告中查看 **EdgeTTS connectivity**。**Ready** 表示 FFmpeg 偵測到了可聽見的音訊，而不只是安裝了套件。
5. 請 Copilot 確認 `video-studio` 畫布和 `life-beyond-earth` 動態工作流程是否可用。先不要執行。

## 檢查結果

- [ ] 開啟 `work/model.txt`，確認裡面的模型 ID 與你選擇的一致。

## 遇到問題時

如果模型清單是空的，請確認你是否已登入 Copilot CLI。如果到了第 10 分鐘還是無法繼續，接下來的實作請搭配預先算繪的範例進行。

---

[下一個實作](../02-first-launch/README.zh-TW.md)
