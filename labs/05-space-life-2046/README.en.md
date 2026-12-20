# 05 · Life beyond Earth: run Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**10 minutes · Use the same skills and a new story to see how a dynamic workflow coordinates the work.**

**Add Video Studio now.** Download [Video Studio](../../docs/assets/video-studio.zip) outside the checkout. Unzip it and review the four files before deciding whether to trust them. Copy the `video-studio` folder into `.github/extensions/` in your Lab 1 worktree (create `extensions` if needed). Check that `.github/extensions/video-studio/extension.mjs` exists. Don’t overwrite an existing extension.

In Session 5, ask Copilot to **reload extensions, confirm the video-studio canvas and life-beyond-earth workflow are registered, then open Video Studio**. Choose a language and review `work/style.md`. Enter the request below in the canvas.

## Enter this in Video Studio

```text
Create a 30-second comedy about life in 2046. Start with a sealed coffee cup in orbit, then show a lunar hop, a greenhouse and a delay in calling Earth. End with “Goodnight, Earth.” Make it clear this is fiction.
```

1. Start the workflow. Follow the highlighted steps as the director drafts your storyboard. You can also select **Workflows** above the chat box to inspect the run.
2. Read the six scenes. Ask for a funnier coffee line in the canvas and select **Request revision**. Compare both versions.
3. Choose **Approve and render** to make the video or **Cancel** to stop without rendering. If you approve, follow the render and checks, then play the video in the canvas and open the subtitle files.

## Check your result

- [ ] Listen for your revised line. Check that coffee floats in orbit and the astronaut lands after jumping on the Moon. Which parts of the workflow could you reuse for a different story?

## If you're stuck

If a skill is missing, return to Lab 3 or 4 in this checkout and reload the saved skill. Select **Refresh** in the canvas after fixing any setup issues. If the extension or dynamic workflows are unavailable, ask `produce-video` to use the `future` project with `work/style.md` in chat. If you can't render, watch the example below. Its opening and closing lines differ from your request.

## Pre-rendered examples

[MP4](../../docs/media/future.en.mp4) · [SRT](../../docs/media/future.en.srt) · [VTT](../../docs/media/future.en.vtt) · [JSON](../../docs/media/future.en.json) · [Storyboard](../../content/plans/future.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.en.jpg" src="../../docs/media/future.en.mp4"></video>

---

[Workshop overview](../../README.md)
