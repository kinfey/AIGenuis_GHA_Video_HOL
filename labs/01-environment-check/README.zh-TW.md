# 01 · 環境檢查

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**10 分鐘 · 開始製作影片前，先確認已安裝哪些工具，並選擇模型。**

**工作階段 1：設定環境。** 在另一個瀏覽器視窗閱讀指南。`main` 包含完整教學和範例。在現有存放庫之外開啟終端機，執行一次以下命令，將初始檔案下載到新的 `video-lab` 資料夾。

```sh
git clone --single-branch --branch production-engine https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git video-lab
```

在 [GitHub Copilot App](https://github.com/features/ai/github-app) 中將 **video-lab** 開啟為本機專案。選擇 **Workspace → Current checkout**，不要選 **New worktree**。先檢閱 `.github/github-app.yml` 和 `environment-check` 技能，再決定是否信任。Microsoft Copilot Harness 使用 YAML 中的專案規則，技能負責檢查環境。

五個實作都使用這個資料夾。等目前的工作完成後再手動建立工作階段。不要使用 `/spawn` 或從對話分支，以免帶入先前的指示。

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
- [ ] 確認分支為 `production-engine`。傳送 `/skills`，確認專案技能只有 `environment-check`。如果已有 `produce-video`，請使用全新的初始工作副本。

## 遇到問題時

如果模型清單是空的，請確認你是否已登入 Copilot CLI。如果到了第 10 分鐘還是無法繼續，接下來的實作請搭配預先算繪的範例進行。

---

[下一個實作](../02-first-launch/README.zh-TW.md)
