# 04 · A cinematic mission: choose a style

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Workshop overview](../../README.md)

**12 minutes · Turn a creative choice into reusable instructions, then join two chapters into a one-minute recap.**

**Session 5: choose a style.** Send `/clear` once more in the same worktree. Keep it for Lab 5. Watch part of [NASA's Artemis II animation](https://www.youtube.com/watch?v=Ke6XX8FHOHM). Note a time and a detail you like. If playback fails, describe your own preference and label it as your idea. The [real mission](https://www.nasa.gov/mission/artemis-ii/) is a lunar flyby. Your second chapter imagines a landing.

## Send this in Copilot

```text
Create .github/skills/reference-style/SKILL.md with name and description. Take a video reference and explain what you can actually see or hear. If you can't play it, ask for my observations. Ask which moments I like, why and what to avoid. Turn my choices into instructions I can review. Save the approved instructions in work/style.md. Use the project's original score. Don't download or copy the film or its audio.
```

1. Review the file. Send `/skills reload`, then `/skills` in the same chat. Check that `reference-style` appears.
2. Ask **Use reference-style with https://www.youtube.com/watch?v=Ke6XX8FHOHM.** Share your timecode and preference. For example, ask for a short sentence before arrival so you can hear the music. Approve `work/style.md`.
3. Ask **Use produce-video with work/style.md and the cinematic project. Continue my science chapter without repeating the introduction. Explain slowing down, a hypothetical descent and lunar gravity in English, Simplified Chinese and Traditional Chinese.** Review and approve each plan. Compare the result with your style choice.
4. Check both English MP4s have matching SRT and VTT files. If either is missing at minute 48, use the fallback below. Ask **Run engine/recap.py with my revised English science MP4 first, then the new English cinematic MP4 and --output-dir work/recap. Open work/recap/recap.mp4.**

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
