# 05 · Life beyond Earth: run Video Studio

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**10 minutes · Use Video Studio to preview, revise and render a 30-second story with a dynamic workflow.**

Continue in your **production-engine** worktree. Video Studio uses the SDK model you chose in Lab 1 (`work/model.txt`). It replaces `produce-video` for this lab and doesn’t require either skill from Labs 3 and 4.

## Open Video Studio

Download [Video Studio](../../docs/assets/video-studio.zip). Leave the ZIP file compressed. Replace `PATH_TO_ZIP` below with the full path to the downloaded file and send the prompt in Copilot.

```text
Open the local ZIP at "PATH_TO_ZIP". Check that video-studio contains only extension.mjs, workflow.mjs, server.mjs and index.html. Show me what the files do and ask me to review and approve them before installing or running anything.

After I approve, extract those files directly into .github/extensions/video-studio/ in this worktree. If an existing version differs, ask before replacing it and back it up under work/ first. Leave the engine unchanged.

Reload extensions. Confirm that the video-studio canvas and the video-production dynamic workflow are registered, then open Video Studio in this session. Don’t start a video.
```

Only approve installation if you trust the extension.

## Find the dynamic workflow

The Copilot dynamic workflow is part of the extension Copilot just installed. Open `.github/extensions/video-studio/extension.mjs` and find `defineWorkflow()`. It defines `video-production`. At the bottom of the file, `joinSession()` registers the workflow and the canvas with Copilot.

Open `workflow.mjs` in the same folder and find `produce()`. It calls `engine/director.mjs` to draft the storyboard and `engine/shotlist.py` to preview it. It waits for your approval before calling `engine/render.py`.

The canvas is the part you interact with. `index.html` displays the storyboard and controls. `server.mjs` passes your request, revisions and approval to the workflow.

Choose your language. To reuse Lab 4’s style, enter `work/style.md` in **Style file** and select **Load style**. You can use another `.md` or `.txt` path relative to the project root or leave it blank. Check the text before starting. Copilot receives the story, any source notes and the loaded style.

For this example, select `future` under **Animation** and paste the prompt below into **Your story**. For your own story, choose **Find a match** and add any facts you want the script to use under **Source notes**.

## Enter this in Video Studio

```text
Create a 30-second comedy about life in 2046. Start with a sealed coffee cup in orbit, then show a lunar hop, a greenhouse and a delay in calling Earth. End with “Goodnight, Earth.” Make it clear this is fiction.
```

Select **Start workflow**. Follow the highlighted steps as Copilot drafts the storyboard. You can also select **Workflows** above the chat box to follow the run.

If no animation matches, choose **Cancel** to change your brief or **Ask Copilot to add animation** to let Copilot extend `engine/player.js`, `engine/director.mjs` and `engine/render.py` for a new programmed animation. Once Copilot confirms it’s registered in `engine/animations.json`, select **Refresh animations**, choose the new ID and start again. This doesn’t approve the video.

During **Review**, play the silent preview and compare the animation with the six shots. Each shot shows its timing, title, narration and caption. Only **Approve and render** sends the latest narration to EdgeTTS for voiceover.

Read all six shots. Enter the following prompt in **What would you change?**

```text
Make the opening line a joke about my coffee floating away before I can drink it. Keep the other five shots the same.
```

Select **Request revision** and compare the two versions. Choose **Approve and render** to make the video or **Cancel** to stop without rendering.

After you approve, the workflow runs `engine/render.py` to generate the voiceover and video, then checks the result. When the canvas shows **Ready**, play the MP4 and open the SRT or VTT subtitles.

## Check your result

- [ ] Listen for your revised line. Check that coffee floats in orbit and the astronaut lands after jumping on the Moon. Which parts of the workflow could you reuse for a different story?

## If you're stuck

If Video Studio won’t open, check that the four extension files are directly inside `.github/extensions/video-studio/` and that your worktree includes `engine/shotlist.py`. Reload the extension. If the model is missing or unavailable, use Lab 1 to choose an available model and refresh the canvas.

If you can’t render the video, watch the example below. Its opening and closing lines differ from your request.

## Pre-rendered examples

[MP4](../../docs/media/future.en.mp4) · [SRT](../../docs/media/future.en.srt) · [VTT](../../docs/media/future.en.vtt) · [JSON](../../docs/media/future.en.json) · [Storyboard](../../content/plans/future.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.en.jpg" src="../../docs/media/future.en.mp4"></video>

---

[Workshop overview](../../README.md)
