# 03 · Science aboard: create a production skill

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**20 minutes · Create a skill that waits for your approval before turning a storyboard into a video.**

**Session 3: create the skill.** Finish the plain run. Move its outputs, drafts and caches outside `video-lab` using your file manager. Keep `.venv`, `node_modules`, `work/model.txt` and `work/setup.html` in place. Check for other changes, including new scripts. Save any work you want to keep outside the folder and undo only the changes from that attempt. If you can’t restore the same starting conditions, note the difference.

Start a fresh **Current checkout** session in the same folder and send this request.

## Send this in Copilot

```text
Create .github/skills/produce-video/SKILL.md with name and description. Require only a request. Accept optional source notes, project, languages and style instructions. Choose the closest existing project if omitted. Use my language if supported, otherwise English. Only create a new project if I explicitly ask. For a new project, add its brief and storyboards, update the director and renderer to accept it and add the animation to engine/player.js.
Run engine/director.mjs with my chosen model, --model, --project, --lang, --request and --output. Use --source-notes and --style for supplied files. Show the project, languages and six scenes. Ask for feedback. Use --revision with the previous draft and --feedback for changes. For translations, pass the revised English JSON to --revision with the target --lang. Show each revision and wait for explicit approval. Stop if I cancel.
Render each approved file with engine/render.py --plan and --output-dir in a separate work/runs folder. Keep earlier cuts. Check the MP4 and subtitles, then open the result. Create the skill now without running it.
```

Review the saved skill. Send `/skills reload`, then `/skills` separately. Confirm `produce-video` is listed. Reloading doesn’t require a commit or a new session.

**Session 4: repeat the request.** Start another **Current checkout** session manually so the conversation about writing the skill isn’t included. Check `/skills`, use the same settings as Lab 2 and start the timer. Only the skill invocation changes.

```text
Use produce-video: Create a 30-second, first-person animated rocket journey to a lunar landing in 9:16.
```

Review the storyboard and approve it if it matches the request. Stop timing at the first result or failure. Fill in both columns outside the checkout. Count required approvals separately from help you gave when Copilot got stuck. One pair of runs shows what happened this time, not a guaranteed improvement.

| What happened? | Plain prompt | `produce-video` |
|---|---|---|
| Tools used, in order | | |
| Asked for storyboard approval? | | |
| Narration and subtitles present? | | |
| Playable 30-second portrait MP4? | | |
| What did Copilot verify? | | |
| Extra interventions | | |
| Elapsed time | | |

## Reuse the skill for a science video

A storyboard lists what you'll see and hear in each scene. Read [NASA's Moon facts](https://science.nasa.gov/moon/facts/) and pick a fact to check in the draft.

1. Send **Use produce-video to explain how a rocket reaches the Moon in English. Include this NASA fact: [paste your fact].** Check that Copilot chose `science`. Its six programmed scenes each last five seconds. Changing a caption won't change the animation.
2. Ask for a clearer line about coasting with the engine off. Check the revision against your source and the visuals. Approve it, then listen for the new line and check its subtitle.
3. Send **Use produce-video again. Explain orbit in everyday language. Keep the first cut and make English, Simplified Chinese and Traditional Chinese versions from the revised English copy.** Review all three storyboards before approving them.

## Check your result

- [ ] Compare the same scene in all three videos. Check for clipped speech and unreadable captions. Keep the revised English MP4 and its SRT and VTT files for Lab 4.

## If you're stuck

If rendering is still running at minute 38, use the examples below for comparison. If the skill isn't listed, check its folder name and the `name` and `description` at the top of `SKILL.md`. Save and reload again. If a line is too long, shorten it and review the new draft.

## Pre-rendered examples

[MP4](../../docs/media/science.en.mp4) · [SRT](../../docs/media/science.en.srt) · [VTT](../../docs/media/science.en.vtt) · [JSON](../../docs/media/science.en.json) · [Storyboard](../../content/plans/science.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.en.jpg" src="../../docs/media/science.en.mp4"></video>

---

[Next lab](../04-cinematic-mission/README.md)
