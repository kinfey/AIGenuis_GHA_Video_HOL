# MOONSHOT：用 GitHub Copilot App 组建 AI 视频制作团队

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

> 从一个 Prompt，到一个可复现、可解释、可交付的多媒体应用。

你是 Moonshot 视频工作室的制片。导演、科学编辑、动效设计师、配音师与质检员，今天由你和 Copilot 一起协作。目标不是学会每行代码，而是把想法变成能验收的作品。

**[GitHub Pages](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-CN/)** · **[GitHub](https://github.com/kinfey/AIGenuis_GHA_Video_HOL)** · **[Slides](docs/slides/README.md)** · **[Evidence](docs/evidence/production.json)**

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

## 开课前与一小时边界

五站合计 **60 分钟（10＋8＋17＋15＋10）**。第 1 站包含安装与检查；首次下载系统工具、慢速网络或账号审批无法保证十分钟完成。讲师应准备已下载的安装程序及仓库压缩包；未就绪者在第 10 分钟切换“观摩预制成品”，不把安装等待偷偷移到课外。

**需要**：GitHub 账号、可用 Copilot 方案或已批准模型供应商、Gemini 4 Neon 权限、Git、Python 3.11+、Node.js 22.19+、ffmpeg/ffprobe、Chrome/Chromium、网络及约 2 GB 空间。App 与 CLI/SDK 可能需要分别确认 GitHub 登录；Microsoft 365 不是视频实验的前提。模型调用消耗方案额度，可用性因账号而异。

**学员全程使用 GitHub Copilot App**：打开仓库／文件夹、选模型、贴 Prompt、检查文件、批准经审查的命令、在内置浏览器播放。文中的命令交给 App 代理执行，不要求另开外部终端。Python、ffmpeg 和 Hyperframes 是本机工具，不是 App 内置视频模型。


| # | Lab | min | Role |
|---|---|---:|---|
| 01 | [任务控制室：准备工作](labs/01-mission-control/README.zh-CN.md) | 10 | 制片／环境管理 |
| 02 | [第一次发射：一个 Prompt](labs/02-first-launch/README.zh-CN.md) | 8 | 导演／模型协作 |
| 03 | [让科学上船：三语视频引擎](labs/03-science-engine/README.zh-CN.md) | 17 | 科学编辑／工程师／配音 |
| 04 | [电影感任务：借鉴 NASA](labs/04-cinematic-mission/README.zh-CN.md) | 15 | 美术指导／音乐／剪辑 |
| 05 | [2046：太空生活脑洞](labs/05-space-life-2046/README.zh-CN.md) | 10 | 编剧／总验收 |

## 交付与能力边界

- 四种剪辑 × 三种语言：12 支 30 秒、540×960、24 fps MP4，含真实 EdgeTTS 语音、烧录字幕及 SRT/VTT。
- 可编辑分镜、真实 Gemini SDK 草稿、原创程序插画动画、原创程序配乐、检查报告与三语课件。
- Gemini 4 Neon 负责规划、代码和分镜；不能将“返回代码”称为原生文生视频。必须实际执行工具才能交付 MP4。
- 参考片是 **Artemis II 绕月而非登月**。本实验为虚构登月，数天压缩为 30 秒，距离不按比例。真空不传声，旁白和音乐是非场景音。
- NASA 影片仅供链接参考，不下载其配乐，不逐镜复制，不用 NASA 标志，不代表官方背书。NASA 频道中的第三方音乐不自动属于公有领域。


## 可播放交付物

[直接打开示范，不需要本机工具](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/zh-CN/#screening)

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

## Sources / 简体中文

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
