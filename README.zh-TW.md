# MOONSHOT：用 GitHub Copilot App 組建 AI 影片製作團隊

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

> 從一個 Prompt，到一個可重製、可解釋、可交付的多媒體應用。

你是 Moonshot 影片工作室的製片。導演、科學編輯、動態設計師、配音師與品質把關者，今天由你與 Copilot 一起協作。目標不是學會每一行程式，而是把想法變成能驗收的作品。

**[GitHub Pages](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-TW/)** · **[GitHub](https://github.com/kinfey/AIGenuis_GHA_Video_HOL)** · **[Slides](docs/slides/README.md)** · **[Evidence](docs/evidence/production.json)**

## AI Genius PowerPoint / 三語簡報 / 三语课件

Each presentation contains 31 slides. The generated AI Genius PowerPoints are in
[`ppt/`](ppt/README.md), with editable technical diagrams, first-party product marks,
real experiment screenshots, presenter notes and native fade transitions.
The original template and classification metadata are retained.

每種語言 31 頁；新版 AI Genius PPTX 位於 `ppt/`，包含官方產品標誌、圖表與實驗截圖。
每种语言 31 页；新版 AI Genius PPTX 位于 `ppt/`，包含官方产品标志、图表与实验截图。

| Language | Download PowerPoint | Browser presentation |
|---|---|---|
| English | [PPTX](ppt/moonshot.en.pptx?raw=true) | [31 slides](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/slides/moonshot.en.html) |
| 简体中文 | [PPTX](ppt/moonshot.zh-CN.pptx?raw=true) | [31 slides](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/slides/moonshot.zh-CN.html) |
| 繁體中文 | [PPTX](ppt/moonshot.zh-TW.pptx?raw=true) | [31 slides](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/slides/moonshot.zh-TW.html) |

## 開課前與一小時界線

正式五站共 **60 分鐘（10＋8＋17＋15＋10）**。第 1 站包含安裝／檢查；慢速網路、首次下載作業系統套件或帳號審批不能保證十分鐘完成。講師應提供已下載的安裝程式及本倉庫壓縮檔；未就緒者在第 10 分鐘切換「觀摩預製成品」，不要把安裝等待藏到課外。

**需要**：GitHub 帳號、可用 Copilot 方案或已核准模型供應商、Gemini 4 Neon 權限、Git、Python 3.11+、Node.js 22.19+、ffmpeg/ffprobe、Chrome/Chromium、網路與約 2 GB 可用空間。App、CLI/SDK 可能需要各自確認 GitHub 登入；Microsoft 365 帳號不是影片實驗的前提。SDK 模型呼叫會消耗方案額度，配額與供應情況依帳號而異。

**所有學員操作都在 GitHub Copilot App**：開啟倉庫／資料夾、選擇模型、貼 Prompt、檢視檔案、允許經審查的命令、在內建瀏覽器播放。以下命令是讓 App 的代理執行的透明配方，不要求另開外部終端。Python/ffmpeg/Hyperframes 是 App 使用的本機工具，不是 App 內建的影片模型。


| # | Lab | min | Role |
|---|---|---:|---|
| 01 | [任務控制室：準備工作](labs/01-mission-control/README.zh-TW.md) | 10 | 製片／環境管理 |
| 02 | [第一次發射：一個 Prompt](labs/02-first-launch/README.zh-TW.md) | 8 | 導演／模型協作 |
| 03 | [讓科學上船：三語影片引擎](labs/03-science-engine/README.zh-TW.md) | 17 | 科學編輯／工程師／配音 |
| 04 | [電影感任務：借鑑 NASA](labs/04-cinematic-mission/README.zh-TW.md) | 15 | 美術指導／音樂／剪輯 |
| 05 | [2046：太空生活腦洞](labs/05-space-life-2046/README.zh-TW.md) | 10 | 編劇／總驗收 |

## 交付與能力邊界

- 四種剪輯 × 三種語言：12 支 30 秒、540×960、24 fps 的 MP4，含真正 EdgeTTS 語音、燒錄字幕，以及 SRT/VTT。
- 可編輯分鏡 JSON、Gemini SDK 真實草稿、原創插畫程式動畫、原創程序配樂、檢查報告與三語簡報。
- Gemini 4 Neon 在本實驗擔任規劃／程式／分鏡模型；沒有把「回覆程式碼」假稱為原生文字生成影片。App 能執行工具，才會得到 MP4。
- 參考影片是 **Artemis II 繞月而非登月**；本實驗是虛構登月，數天縮成 30 秒、距離非比例。真空不傳聲，旁白與音樂是非場景音。
- NASA 影片僅供連結參考；不下載其配樂、不逐鏡複製，不使用 NASA 標誌，不代表 NASA 背書。第三方音樂不能因出現在 NASA 頻道就視為公有領域。


## 可播放交付物

[直接開啟示範，不需要本機工具](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-TW/#screening)

| Cut | English | zh-CN | zh-TW |
|---|---|---|---|
| baseline | [MP4](docs/media/baseline.en.mp4) | [MP4](docs/media/baseline.zh-CN.mp4) | [MP4](docs/media/baseline.zh-TW.mp4) |
| science | [MP4](docs/media/science.en.mp4) | [MP4](docs/media/science.zh-CN.mp4) | [MP4](docs/media/science.zh-TW.mp4) |
| cinematic | [MP4](docs/media/cinematic.en.mp4) | [MP4](docs/media/cinematic.zh-CN.mp4) | [MP4](docs/media/cinematic.zh-TW.mp4) |
| future | [MP4](docs/media/future.en.mp4) | [MP4](docs/media/future.zh-CN.mp4) | [MP4](docs/media/future.zh-TW.mp4) |

## Rebuild

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/render.py --project all --lang all
.venv/bin/python tools/build_curriculum.py
.venv/bin/python tools/build_site.py
npm test
npm run check
npm run serve
```

Windows: `python3` → `py -3`; `.venv/bin/python` → `.venv\Scripts\python.exe`.

## Sources / 繁體中文

- [GitHub Copilot App quickstart](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app)
- [GitHub Copilot SDK](https://github.com/github/copilot-sdk)
- [Hyperframes](https://github.com/heygen-com/hyperframes)
- [EdgeTTS](https://github.com/rany2/edge-tts)
- [NASA Moon facts](https://science.nasa.gov/moon/facts/)
- [NASA Artemis II mission](https://www.nasa.gov/mission/artemis-ii/)
- [NASA media usage guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/)
- [NASA reference film](https://www.youtube.com/watch?v=Ke6XX8FHOHM)


## License

Original code, teaching text, illustrations and procedural score: [MIT](LICENSE).
Noto subset: SIL OFL, see `engine/assets/OFL.txt`. Dependencies retain their own licenses.
NASA and GitHub names identify referenced products/agencies; no endorsement is implied.
Official product marks retain their owners' rights; see [product-mark sources](docs/assets/brands/SOURCES.md).
