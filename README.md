# MOONSHOT: Build an AI video team with GitHub Copilot App

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

> From one prompt to a reproducible, explainable multimedia application.

You are the producer of Moonshot Studio. Work with Copilot as director, science editor, motion designer, voice producer, and quality engineer. You do not need to understand every line of code: you do need to define and inspect a real deliverable.

**[GitHub Pages](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/en/)** · **[GitHub](https://github.com/kinfey/AIGenuis_GHA_Video_HOL)** · **[Slides](docs/slides/README.md)** · **[Evidence](docs/evidence/production.json)**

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

## Before class and the one-hour boundary

The five stations total **60 minutes (10 + 8 + 17 + 15 + 10)**. Station 1 includes installation/checking. First-time operating-system downloads, slow networks, and account approvals cannot be guaranteed to finish in ten minutes. Instructors should provide downloaded installers and a repository archive. At minute 10, unready participants switch to the completed examples; do not hide installation time outside the schedule.

**Required**: a GitHub account, an eligible Copilot plan or approved provider, access to Gemini 4 Neon, Git, Python 3.11+, Node.js 22.19+, ffmpeg/ffprobe, Chrome/Chromium, network access, and about 2 GB of free space. App and CLI/SDK sign-in may need separate confirmation. Microsoft 365 is not required for the video labs. Model requests use plan allowance; availability and cost depend on the account.

**Everything learners do stays in GitHub Copilot App**: connect a repository/folder, choose a model, paste prompts, inspect files, approve reviewed commands, and play results in the built-in browser. The commands below are transparent recipes for the App's agent, not a requirement to use an external terminal. Python, ffmpeg, and Hyperframes are local tools, not a built-in App video model.


| # | Lab | min | Role |
|---|---|---:|---|
| 01 | [Mission control: get ready](labs/01-mission-control/README.md) | 10 | Producer / environment |
| 02 | [First launch: one prompt](labs/02-first-launch/README.md) | 8 | Director / model collaboration |
| 03 | [Science aboard: the video engine](labs/03-science-engine/README.md) | 17 | Science editor / engineer / voice |
| 04 | [A cinematic mission: learning from NASA](labs/04-cinematic-mission/README.md) | 15 | Art director / score / editing |
| 05 | [2046: life beyond Earth](labs/05-space-life-2046/README.md) | 10 | Writer / final acceptance |

## Deliverables and capability boundaries

- Four cuts × three languages: 12 real 30-second, 540×960, 24 fps MP4s, with EdgeTTS speech, burned-in captions, SRT, and VTT.
- Editable storyboards, genuine Gemini SDK drafts, original illustrated programmatic animation, an original procedural score, inspection evidence, and three-language teaching decks.
- Gemini 4 Neon plans, writes code, and edits storyboards here. Returning code is not native text-to-video generation. Tools must actually execute before an MP4 exists.
- The reference is **Artemis II, a lunar flyby, not a landing**. Our landing is fictional; days are compressed into 30 seconds and distances are not to scale. Vacuum carries no sound; narration and music are non-diegetic.
- The NASA film is linked for reference only. We do not download its score, copy its shot sequence, use NASA insignia, or imply endorsement. Third-party music does not become public domain by appearing on a NASA channel.


## Playable deliverables

[Open the completed example without local tools](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/en/#screening)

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

## Sources / English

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
