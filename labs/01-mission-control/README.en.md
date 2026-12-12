# 01 · Mission control: get ready

[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [Back to overview](../../README.en.md)

**10 minutes · Producer / environment**

## Mission objective

Create a working production folder, understand App/model/tool responsibilities, and check prerequisites.

## Step by step

1. **Minutes 0–2 | Sign in.** Install GitHub Copilot App from the [official download page](https://github.com/features/ai/github-app). Open it and choose **Sign in to GitHub**. Complete browser authorization; never paste tokens into chat. Already installed? Continue.
2. **Minutes 2–4 | Connect the project.** Start a session using **Add GitHub repository**, or use **Open local folder** for the extracted archive. Start at the repository root, not just this lab's subfolder.
3. **Minutes 4–7 | Inventory tools.** Paste the prompt below. Review proposed commands before approving. macOS can use Homebrew, Windows winget, and Linux its package manager; the agent must detect the actual OS instead of copying another platform's commands.
4. **Minutes 7–9 | Install project dependencies.** Have the App run the recipe below. On Windows use `py -3` and `.venv\Scripts\python.exe`; on macOS/Linux use `.venv/bin/python`. Shell activation is unnecessary. Microsoft package proxy routes are already configured.
5. **Minutes 9–10 | Find the controls.** Locate chat, the model picker, permission prompts, files/changes, and the built-in browser. Confirm `gemini-4-neon` using the SDK model list. If unavailable, record that and use the examples; do not silently relabel another model.

```bash
npm ci
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine/doctor.py
node engine/director.mjs --list
```

Do not grant unrestricted approval to the entire computer. Dependency installation contacts package services; the SDK sends public storyboard text; EdgeTTS sends narration text. Do not include private media, secrets, or unauthorized voices.


## Paste into Copilot App

```text
Act as our video studio's production assistant. First inspect the OS, Python, Node.js, Git, ffmpeg/ffprobe, Chrome and Copilot CLI without changing anything. Propose the minimum installation plan. At the repository root, use the Microsoft sources in .npmrc and requirements.txt, create .venv and install dependencies. Explain system installation and network transfers before execution; never expose credentials. Run doctor and the SDK model list and report whether Gemini 4 Neon is truly available. Do not claim checks passed without evidence.
```

## Key-step screenshot

![Mission control: get ready](../../docs/assets/screenshots/lab-01.en.png)

This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.

## Acceptance checklist

- [ ] All local doctor checks are true, or observation mode is explicitly recorded.
- [ ] Locate model selection, files, permissions, and browser.
- [ ] Explain: humans define and accept; models plan; tools execute.

## If you get stuck

ffmpeg missing from PATH: restart the App after installation. npm 404: the registry route ends in `/npm/`; PyPI uses `/pypi/simple`. SDK authentication: inspect App GitHub sign-in and CLI/SDK status. Not ready at minute 10? Use the website examples.


---

[Next mission](../02-first-launch/README.en.md)
