# 01 · Environment check

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**10 minutes · Find out what’s installed and choose a model before you start making videos.**

**Session 1: create your workshop worktree.** Keep this guide open in a separate browser. The `main` branch contains the guides and examples. You’ll work from `production-engine`, which contains the tools without the walkthrough.

1. Sign in to [GitHub Copilot App](https://github.com/features/ai/github-app). Below the prompt box, select **Computer**, then open the **Chat** or repository menu.
2. Choose **Add from URL**, paste `https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git` and wait for the repository to open. If you’ve already added it, select `AIGenuis_GHA_Video_HOL` instead.
3. Open **Worktree** below the prompt box. Under **Where to work**, turn on **New worktree**. Select **Branch**, search for `production-engine` and select it instead of `main`. If it’s missing, check the repository URL and ask the workshop host before continuing.
4. Check that the selector shows **Worktree production-engine** before sending the prompt below. The App creates your own branch from this starting point, so its name may change. Review `.github/github-app.yml` and the `environment-check` skill before deciding whether to trust them.

Keep this worktree open for all five labs. When a lab asks for a fresh session, save your notes outside the worktree and send [`/clear`](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands) on its own. It clears the conversation, not your installed tools or files. Don’t create another worktree, fork the chat or use `/spawn`.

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
- [ ] Run `/skills`. The only project skill should be `environment-check`. If you see `produce-video`, the workshop README or a `labs/` folder, check that you started from the clean `production-engine` branch.

## If you're stuck

If the model list is empty, check your Copilot CLI sign-in. If you’re still blocked at minute 10, follow along with the pre-rendered examples in the remaining labs.

---

[Next lab](../02-first-launch/README.md)
