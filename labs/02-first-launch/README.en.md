# 02 · First launch: try one prompt

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**8 minutes · See how Copilot interprets a request when you don't tell it which tools to use.**

**Session 2: try the plain prompt.** Send `/clear` in the Lab 1 worktree. Confirm `work/model.txt` is still there before continuing. Keep the same App model, mode and permissions for both attempts. Leave the guide, examples and previous chats out of the session. Start a timer and send only this request.

## Send this in Copilot

```text
Create a 30-second, first-person animated rocket journey to a lunar landing in 9:16.
```

Read Copilot's explanation and watch the tool calls. Which tools does it look for? Where does it hesitate or ask for help? Compare the command it ran with the file it opens. Did it make a video, write code or find a sample?

Record the time, tools, storyboard approval, narration, subtitles, playback, validation and number of times you helped. Stop timing before any follow-up. Record a failed attempt too. Keep your notes outside the checkout.

## Check your result

- [ ] Play the new MP4. Look for a cockpit view, a portrait frame and a 30-second running time.
- [ ] Note one decision you'd like Copilot to remember in Lab 3.

## If you're stuck

If you don’t get a playable video, try this after recording the first result:

> Use engine/director.mjs with the original request, --project baseline, --lang en and my chosen model. Show me the storyboard. After approval, use engine/render.py --plan with --output-dir work/first-attempt. Check the MP4 and subtitles.

If that fails, play the example below in your browser. Don’t count the follow-up or example as the first result.

## Pre-rendered examples

[MP4](../../docs/media/baseline.en.mp4) · [SRT](../../docs/media/baseline.en.srt) · [VTT](../../docs/media/baseline.en.vtt) · [JSON](../../docs/media/baseline.en.json) · [Storyboard](../../content/plans/baseline.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.en.jpg" src="../../docs/media/baseline.en.mp4"></video>

---

[Next lab](../03-science-engine/README.md)
