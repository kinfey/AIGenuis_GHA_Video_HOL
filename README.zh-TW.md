# AI 影片工作室：從創意到自動化工作流程

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

**在 GitHub Copilot App 中製作一支 60 秒的探月科普短片。**

先用一句話說出你的需求，再建立兩個技能，讓 Copilot 根據你的回饋撰寫分鏡腳本、錄製旁白、製作動畫並加上字幕。最後，用 Video Studio 製作一部以 2046 年為背景的喜劇短片。

## 開始之前

請預留 60 分鐘，包含設定環境的時間。你需要 GitHub 帳號、Copilot 使用權限、網路連線，以及約 2 GB 的可用磁碟空間。在另一個瀏覽器視窗閱讀 `main` 分支上的指南或工作坊網站。在實作 1 選擇 **Add from URL**，從 `production-engine` 建立一個工作樹。五個實作共用這個工作樹，只需安裝一次相依套件。

分鏡腳本會傳送給你選擇的模型，旁白文字則會傳送給 EdgeTTS。請使用公開資料。呼叫模型可能會用到訂閱方案的額度。如果設定環境超過 10 分鐘，請搭配下方的範例繼續練習。

| # | Lab | 分鐘 | 檢查結果 |
|---|---|---|---|
| 01 | [環境檢查](labs/01-environment-check/README.zh-TW.md) | 10 | 檢查工具 |
| 02 | [首次發射：試用一則提示詞](labs/02-first-launch/README.zh-TW.md) | 8 | 觀察 Copilot 如何工作 |
| 03 | [太空科普：建立影片製作技能](labs/03-science-engine/README.zh-TW.md) | 20 | 審核並翻譯分鏡腳本 |
| 04 | [用電影鏡頭呈現探月任務：選擇風格](labs/04-cinematic-mission/README.zh-TW.md) | 12 | 串接兩個章節 |
| 05 | [地球以外的生活：執行 Video Studio](labs/05-space-life-2046/README.zh-TW.md) | 10 | 執行動態工作流程 |

## 你將製作什麼

你將把兩個各 30 秒的章節串成一支短片，介紹太空船如何抵達月球，以及假設要在月球上著陸，過程會是什麼樣子。Artemis II 是飛掠月球的任務。登月情節和 2046 年的故事都是虛構的。

Copilot 會協助你撰寫腳本。專案會用程式繪製場景，並將旁白與原創配樂混音。技能儲存在 `.github/skills/`，影片則儲存在 `work/`。下方的範例都已事先算繪完成。

## 預先算繪的範例

[在瀏覽器中播放範例](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-TW/#screening)

| MP4 | English | 简体中文 | 繁體中文 |
|---|---|---|---|
| baseline | [MP4](docs/media/baseline.en.mp4) | [MP4](docs/media/baseline.zh-CN.mp4) | [MP4](docs/media/baseline.zh-TW.mp4) |
| science | [MP4](docs/media/science.en.mp4) | [MP4](docs/media/science.zh-CN.mp4) | [MP4](docs/media/science.zh-TW.mp4) |
| cinematic | [MP4](docs/media/cinematic.en.mp4) | [MP4](docs/media/cinematic.zh-CN.mp4) | [MP4](docs/media/cinematic.zh-TW.mp4) |
| future | [MP4](docs/media/future.en.mp4) | [MP4](docs/media/future.zh-CN.mp4) | [MP4](docs/media/future.zh-TW.mp4) |

## License

Original code, teaching text, illustrations and procedural score: [MIT](LICENSE).
Noto subset: SIL OFL, see [OFL.txt](engine/assets/OFL.txt). Dependencies retain their own licenses.
NASA and GitHub names identify referenced products/agencies; no endorsement is implied.
Official product marks retain their owners' rights; see [product-mark sources](docs/assets/brands/SOURCES.md).
