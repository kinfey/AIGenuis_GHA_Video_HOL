# 02 · First launch: try one prompt

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**8 minutes · See how Copilot interprets a request when you don't tell it which tools to use.**

Send only the request below. Give Copilot a chance to find its own approach before you help.

## Send this in Copilot

```text
Create a 30-second, first-person animated rocket journey to a lunar landing in 9:16.
```

Read Copilot's explanation and watch the tool calls. Which tools does it look for? Where does it hesitate or ask for help? Compare the command it ran with the file it opens. Did it make a video, write code or find a sample?

## Check your result

- [ ] Play the new MP4. Look for a cockpit view, a portrait frame and a 30-second running time.
- [ ] Note one decision you'd like Copilot to remember in Lab 3.

## If you're stuck

If you don't get a playable new video, send this follow-up:

> Run engine/render.py --project baseline --lang en --output-dir work/first-attempt with the project Python interpreter. Open the new MP4 and check its duration and portrait format. Tell me where it failed if you can't finish.

If that also fails, open the local MP4 below. Record where the live attempt stopped.

## Pre-rendered examples

[MP4](../../docs/media/baseline.en.mp4) · [SRT](../../docs/media/baseline.en.srt) · [VTT](../../docs/media/baseline.en.vtt) · [JSON](../../docs/media/baseline.en.json) · [Storyboard](../../content/plans/baseline.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.en.jpg" src="../../docs/media/baseline.en.mp4"></video>

---

[Next lab](../03-science-engine/README.md)
