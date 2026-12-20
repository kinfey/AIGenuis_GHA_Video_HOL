# 01 · 環境檢查

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**10 分鐘 · 開始製作影片前，先確認已安裝哪些工具，並選擇模型。**

**工作階段 1：建立工作樹。** 在另一個瀏覽器視窗閱讀指南。`main` 包含指南和範例。你將從 `production-engine` 開始，這個分支包含工具，不含教學。

1. 登入 [GitHub Copilot App](https://github.com/features/ai/github-app)。在輸入框下方選擇 **Computer**，開啟 **Chat** 或存放庫選單。
2. 選擇 **Add from URL**，貼上 `https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git`，等候存放庫開啟。如果已加入，請直接選擇 `AIGenuis_GHA_Video_HOL`。
3. 開啟輸入框下方的 **Worktree**。在 **Where to work** 中開啟 **New worktree**。選擇 **Branch**，搜尋並選擇 `production-engine`，不要選 `main`。如果找不到，請核對存放庫網址並聯絡主持人，確認後再繼續。
4. 傳送下方提示詞之前，確認選擇器顯示 **Worktree production-engine**。App 會從這個分支建立你的工作分支，因此分支名稱可能會改變。先檢閱 `.github/github-app.yml` 和 `environment-check` 技能，再決定是否信任。

五個實作都使用這個工作樹。需要新工作階段時，先把筆記儲存在工作樹之外，再單獨傳送 [`/clear`](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands)。這會清除對話，保留已安裝的工具和檔案。不要另建工作樹、從對話分支或使用 `/spawn`。

## 在 Copilot 中傳送以下提示詞

```text
執行 environment-check 技能。安裝任何項目之前，先在 HTML 檢視器中開啟 work/setup.html 給我看。問我想安裝哪些缺少的項目。
```

1. 閱讀報告。**Missing** 表示找不到該工具。**Needs attention** 表示檢查失敗或版本不相容。**Not checked** 表示你還需要確認存取權限。
2. 檢視建議執行的命令。只核准你想做的變更，再請 Copilot 更新報告。
3. 如果你準備好連線到 Copilot，就允許執行模型檢查。請優先選擇 Gemini 4 Neon；如果無法使用，請從 SDK 清單中選擇其他模型。App 內的模型選擇器是獨立的。
4. 若要測試旁白，請允許 Copilot 將「The Moon orbits Earth.」傳送至 EdgeTTS。在更新後的報告中查看 **EdgeTTS connectivity**。**Ready** 表示 FFmpeg 偵測到了可聽見的音訊，而不只是安裝了套件。

## 檢查結果

- [ ] 開啟 `work/model.txt`，確認裡面的模型 ID 與你選擇的一致。
- [ ] 傳送 `/skills`，確認專案技能只有 `environment-check`。如果看到 `produce-video`、工作坊 README 或 `labs/` 資料夾，請檢查是否從乾淨的 `production-engine` 分支開始。

## 遇到問題時

如果模型清單是空的，請確認你是否已登入 Copilot CLI。如果到了第 10 分鐘還是無法繼續，接下來的實作請搭配預先算繪的範例進行。

---

[下一個實作](../02-first-launch/README.zh-TW.md)
