# 01 · Environment check

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**10 minutes · Find out what’s installed and choose a model before you start making videos.**

**Session 1: set up one checkout.** Keep this guide open in a separate browser. `main` contains the walkthrough and examples. Run this command once in a terminal outside any existing repository to download just the starter into a new `video-lab` folder.

```sh
git clone --single-branch --branch production-engine https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git video-lab
```

Open **video-lab** as a local project in [GitHub Copilot App](https://github.com/features/ai/github-app). Choose **Workspace → Current checkout**, not **New worktree**. Review `.github/github-app.yml` and the `environment-check` skill before deciding whether to trust them. The Microsoft Copilot Harness uses the YAML for project rules. The skill checks your setup.

Keep this folder for all five labs. Finish each session before starting the next. Don’t use `/spawn` or fork a chat: those can carry instructions into the next attempt.

## Send this in Copilot

```text
Run the environment-check skill. Show me work/setup.html in the HTML viewer before installing anything. Ask which missing items I want to install.
```

1. Read the report. **Missing** means a tool wasn't found. **Needs attention** means a check failed or a version is incompatible. **Not checked** means you still need to verify access.
2. Review the proposed commands. Approve only the changes you want, then ask Copilot to refresh the report.
3. Allow the model check if you're ready to connect to Copilot. Choose Gemini 4 Neon if available, or pick another model from the SDK list. The App's model picker is separate.
4. To test narration, let Copilot send “The Moon orbits Earth.” to EdgeTTS. Check **EdgeTTS connectivity** in the refreshed report. **Ready** means FFmpeg detected audible audio, not just that the package is installed.

## Check your result

- [ ] Open `work/model.txt` and confirm it contains the model ID you chose.
- [ ] Check that the branch is `production-engine`. Run `/skills` and confirm `environment-check` is the only project skill. If you see `produce-video`, start with a clean starter checkout.

## If you're stuck

If the model list is empty, check your Copilot CLI sign-in. If you’re still blocked at minute 10, follow along with the pre-rendered examples in the remaining labs.

---

[Next lab](../02-first-launch/README.md)
