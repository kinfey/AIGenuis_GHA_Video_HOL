# 04 · A cinematic mission: choose a style

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**12 minutes · Turn a creative choice into reusable instructions, then join two chapters into a one-minute recap.**

In Lab 3, you chose what the narrator would say. Now you’ll decide how to phrase it and how much time to leave for music. You’ll reuse those choices in Lab 5.

## Create a style skill

Create a new session on the **production-engine** branch. Leave **New worktree** off so you can use the files you made in Lab 3.

Watch part of [NASA’s Artemis II animation](https://www.youtube.com/watch?v=Ke6XX8FHOHM). Note a timestamp and a detail you like. If you can’t play the video, use your own idea and tell Copilot it’s yours.

[Artemis II](https://www.nasa.gov/mission/artemis-ii/) is a lunar flyby. The landing in your second chapter is fictional.

Send the entire block below as one message. Copilot creates only `SKILL.md`.

## Send this in Copilot

```text
Create only .github/skills/reference-style/SKILL.md. Save everything from the first --- line to the end of this message exactly as written. Don’t run the skill. Explain each input and what happens if I leave it out.

---
name: reference-style
description: Turn a participant's observations about a reference video or their own preferences into reusable video style instructions. Save only the approved version to work/style.md.
---

# Choose a video style

## Inputs

| Input | What it means | If omitted |
|---|---|---|
| `reference` | A link to a video or a description of a moment in it. | Ask for a preference in the participant's own words. A video is optional. |
| `moment` | A timestamp or scene and the detail the participant noticed. | Ask which moment stood out. Skip this if there is no reference. |
| `preference` | What the participant likes and why, such as a short line that leaves room for music. | Ask what they want the audience to notice or feel. |
| `avoid` | Anything to leave out, such as a long introduction. | Ask once. If they have no preference, omit this section. |

## Discuss the reference

1. Respond in the participant's language. Use what they already told you. Ask only for missing details.
2. Describe only what you can see or hear. If you cannot play the reference, say so and ask what the participant noticed. Distinguish their observations from your suggestions.
3. Do not download or copy the reference video, narration or audio. Ask before sharing private media. Use only the workshop's original score where the project includes music.

## Draft the instructions

1. Show a short draft in chat. Turn each preference into a direction the next storyboard can follow. For example, "I like hearing the music before arrival" could become "Use one short sentence just before arrival."
2. Cover the participant's choices about tone, pacing, wording and what to avoid. Keep the directions reusable across stories and languages. Leave out reference links, timestamps and private details.
3. Keep each shot to five seconds. Explain when a request would require changing the programmed animation or audio mix. Do not promise those changes or edit the engine.

## Review and save

1. Ask whether to revise, approve or cancel. Show the complete draft after each change. Wait for explicit approval of the latest version.
2. If the participant cancels, leave any existing file untouched. If `work/style.md` already exists, confirm replacement before overwriting it.
3. Save the approved directions as UTF-8 Markdown in `work/style.md`. Show the path and stop. Do not draft a storyboard or render a video.
```

Review the saved file. Send these commands one at a time:

```text
/skills reload
```

```text
/skills
```

Check that both `reference-style` and `produce-video` appear in the list.

## Choose your style

```text
Use reference-style with https://www.youtube.com/watch?v=Ke6XX8FHOHM. Ask me what I liked and what I’d change.
```

Share the moment you noted and explain why you liked it. For example, you might want a shorter line before arrival so you can hear the music. Review the instructions and ask for changes. Once you approve them, check that Copilot saved them in `work/style.md`.

## Make the second chapter

```text
Use produce-video with the cinematic project and work/style.md. Continue my revised science chapter without repeating the introduction. Explain how the spacecraft slows down, imagine a lunar descent and show how lunar gravity affects an astronaut’s jump. Make English, Simplified Chinese and Traditional Chinese versions.
```

Review each storyboard before you approve it. Play the same shot in each video. Can you hear the difference your style choice made?

## Join the two English chapters

Check that each English MP4 has matching SRT and VTT files. If either chapter is missing at minute 48, see **If you're stuck** below.

```text
Run engine/recap.py with my revised English science MP4 first and the new English cinematic MP4 second. If you find more than one version, ask me which to use. Use --output-dir work/recap. Open work/recap/recap.mp4.
```

## Check your result

- [ ] Play across 00:30. Check that the story continues, the subtitles stay in sync and the music doesn't cover the voice. The recap should end at 01:00.

## If you're stuck

If a chapter is missing, download the English MP4, SRT and VTT from [Lab 3](../03-science-engine/README.md) or the English Lab 4 examples below. Keep matching filenames together under `work/examples/` and tell Copilot which file to use. The examples repeat the launch. Label the recap as a timing example.

## Pre-rendered examples

[MP4](../../docs/media/cinematic.en.mp4) · [SRT](../../docs/media/cinematic.en.srt) · [VTT](../../docs/media/cinematic.en.vtt) · [JSON](../../docs/media/cinematic.en.json) · [Storyboard](../../content/plans/cinematic.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.en.jpg" src="../../docs/media/cinematic.en.mp4"></video>

[Original score / 原创配乐 / 原創配樂](../../docs/media/original-score.wav)

---

[Next lab](../05-space-life-2046/README.md)
