# 04 · A cinematic mission: learning from NASA

[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [Back to overview](../../README.en.md)

**15 minutes · Art director / score / editing**

## Mission objective

Translate a reference into an actionable style brief and create an original cinematic cut.

## Step by step

1. **Minutes 0–3 | Inspect the reference.** Open the [NASA film](https://www.youtube.com/watch?v=Ke6XX8FHOHM) in the App browser. Its title is *Artemis II to the Moon: Launch to Splashdown (NASA Mission Animation)*. It concerns a lunar flyby and return, not a landing. If playback is unavailable, discuss only verified metadata/mission facts, not imagined shots or music.
2. **Minutes 3–5 | Art direction.** After personally watching, record timecodes, shot scale, mission chapters, caption space, and musical intensity. Record only observed details. This workshop independently chooses “chapter cards / cool HUD / quiet coasting / space at arrival”; it does not claim an exact reconstruction.
3. **Minutes 5–8 | Rights review.** Paste the prompt. Keep fictional-landing and unofficial labels. `engine/render.py::score` synthesizes an original sine-wave chord/arpeggio cue. No original soundtrack is downloaded or melody copied. For external music, record title, author, license and source before publishing.
4. **Minutes 8–12 | Rebuild.** Generate/review a cinematic SDK draft, then render three languages. The original music recedes at 10–15 seconds; narration remains intelligible. This is narrative sound, not sound travelling through space.
5. **Minutes 12–15 | A/B review.** Compare science and cinematic in one language. Identify specific differences in chapters, pacing, framing, copy and sound. Save a style brief and record whether the reference was actually watched.

```bash
npm run plan -- --project cinematic --lang en
.venv/bin/python engine/render.py --project cinematic --lang all
```

**Evidence boundary**: this repository's production verified NASA oEmbed title/author and official media guidance. It does not claim a shot-by-shot or auditory analysis of the source. No source video/audio copy is included.


## Paste into Copilot App

```text
Use NASA https://www.youtube.com/watch?v=Ke6XX8FHOHM as a mission-animation reference for a three-language fictional 9:16 landing using Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK. First state whether you can actually watch/listen; if not, do not invent analysis. Translate observed chapters, pacing, framing and negative space into an independent style brief, not a shot-for-shot copy. Use this project's original score; never extract or copy the reference soundtrack. Artemis II is a flyby, not a landing. Deliver real videos and music provenance.
```

## Key-step screenshot

![A cinematic mission: learning from NASA](../../docs/assets/screenshots/lab-04.en.png)

This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.

## Acceptance checklist

- [ ] No copied NASA footage, soundtrack, insignia, or implied endorsement.
- [ ] Three cinematic cuts contain original music and clear narration.
- [ ] The style brief separates observations, verified metadata, and original choices.

## If you get stuck

YouTube unavailable? Use verified metadata, official mission facts and independent art direction only. Music masking speech? Lower the music gain and remix, not just overall volume. Use cached A/B cuts while rendering.

## Playable deliverables

[MP4](../../docs/media/cinematic.en.mp4) · [SRT](../../docs/media/cinematic.en.srt) · [VTT](../../docs/media/cinematic.en.vtt) · [Metadata](../../docs/media/cinematic.en.json) · [Storyboard](../../content/plans/cinematic.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.en.jpg" src="../../docs/media/cinematic.en.mp4"></video>

[Original score / 原創配樂 / 原创配乐](../../docs/media/original-score.wav)


---

[Next mission](../05-space-life-2046/README.en.md)
