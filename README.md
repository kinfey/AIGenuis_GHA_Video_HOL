# AI Video Studio: From Creative Ideas to Automated Workflows

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

**Build a 60-second lunar science recap in GitHub Copilot App.**

Start with a one-line request. Then create two skills that turn your feedback into a storyboard, voiceover, animation and subtitles. Use Video Studio to make a comedy set in 2046.

## Before you start

Allow 60 minutes, including setup. Use a local GitHub Copilot App session with a GitHub account, Copilot access, an internet connection and about 2 GB of free space. Read the guides on `main` or the workshop website in a separate browser. In Lab 1, choose **Add from URL** and create one worktree from `production-engine`. Use that worktree for all five labs so you only install dependencies once.

Your storyboard goes to the selected model and your narration goes to EdgeTTS. Use public material. Model calls can use your plan allowance. If setup takes more than ten minutes, follow along with the examples below.

| # | Lab | minutes | Check your result |
|---|---|---|---|
| 01 | [Environment check](labs/01-environment-check/README.md) | 10 | Check your tools |
| 02 | [First launch: try one prompt](labs/02-first-launch/README.md) | 8 | Watch Copilot work |
| 03 | [Science aboard: create a production skill](labs/03-science-engine/README.md) | 20 | Approve and translate a storyboard |
| 04 | [A cinematic mission: choose a style](labs/04-cinematic-mission/README.md) | 12 | Join two chapters |
| 05 | [Life beyond Earth: run Video Studio](labs/05-space-life-2046/README.md) | 10 | Run a dynamic workflow |

## What you'll make

Join two 30-second chapters to explain how a spacecraft reaches the Moon and how a hypothetical landing would work. Artemis II is a flyby. The landing and the 2046 story are fictional.

Copilot helps you write the script. The project draws programmed scenes and mixes the voiceover with the original score. Save your skills in `.github/skills/` and your videos in `work/`. The examples below are pre-rendered.

## Pre-rendered examples

[Play the examples in your browser](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/en/#screening)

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
