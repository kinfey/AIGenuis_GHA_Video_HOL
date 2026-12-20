# 01 · Environment check

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**10 minutes · Find out what’s installed and choose a model before you start making videos.**

Sign in to [GitHub Copilot App](https://github.com/features/ai/github-app). Open this repository in a local session. Review `.github/github-app.yml` and the Video Studio extension before you decide whether to trust them. The YAML gives the Microsoft Copilot Harness instructions for this project. The `environment-check` skill describes one task: checking your setup.

## Send this in Copilot

```text
Run the environment-check skill. Show me work/setup.html in the HTML viewer before installing anything. Ask which missing items I want to install.
```

1. Read the report. **Missing** means a tool wasn't found. **Needs attention** means a check failed or a version is incompatible. **Not checked** means you still need to verify access.
2. Review the proposed commands. Approve only the changes you want, then ask Copilot to refresh the report.
3. Allow the model check if you're ready to connect to Copilot. Choose Gemini 4 Neon if available, or pick another model from the SDK list. The App's model picker is separate.
4. To test narration, let Copilot send “The Moon orbits Earth.” to EdgeTTS. Check **EdgeTTS connectivity** in the refreshed report. **Ready** means FFmpeg detected audible audio, not just that the package is installed.
5. Ask Copilot to confirm that the `video-studio` canvas and `life-beyond-earth` dynamic workflow are available. Don't run them yet.

## Check your result

- [ ] Open `work/model.txt` and confirm it contains the model ID you chose.

## If you're stuck

If the model list is empty, check your Copilot CLI sign-in. If you’re still blocked at minute 10, follow along with the pre-rendered examples in the remaining labs.

---

[Next lab](../02-first-launch/README.md)
