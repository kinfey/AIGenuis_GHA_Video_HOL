# 03 · Science aboard: the video engine

[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [Back to overview](../../README.en.md)

**17 minutes · Science editor / engineer / voice**

## Mission objective

Build a reproducible engine: storyboard → science review → voice → motion → localization.

## Step by step

1. **Minutes 0–3 | Science edit.** Open `content/plans/science.*.json`: six five-second shots. Verify momentum, sideways orbital speed, coasting, average distance 384,400 km, silence in vacuum, and lunar gravity about 1/6 Earth. The lunar surface is not zero gravity. Sources are linked from the overview.
2. **Minutes 3–6 | SDK orchestration.** Have the App run `npm run plan -- --project science --lang en`. Inspect the actual draft and provenance under `work/plans/`, line by line. The SDK makes storyboard editing callable; it does not generate pixels. The draft session has tools disabled and cannot operate the machine.
3. **Minutes 6–9 | Trace production.** Open `director.mjs`, `render.py`, and `player.js`. Trace JSON → HTML Canvas → Hyperframes time seeking → per-shot EdgeTTS → FFmpeg five-second alignment/mixing. No line-by-line coding lecture is needed. Narration and captions share one text source.
4. **Minutes 9–14 | Render/localize.** Run one language, then all three. Voices: Xiaoxiao for Simplified, HsiaoChen for Traditional, Aria for English. To use your new draft, review it and pass `--plan work/plans/science.en.json`; other languages need their own generated/reviewed drafts.
5. **Minutes 14–17 | Quality check.** Play the beginning/end in every language. Inspect missing glyphs, caption safe area, cut-off speech, and long English. Run `npm run check`; inspect the same-name JSON for actual render/audio provenance. If full localization exceeds the timebox, render one language and inspect the three cached examples, explicitly noting what was not rebuilt live.

```bash
.venv/bin/python engine/render.py --project science --lang en
.venv/bin/python engine/render.py --project science --lang all
```

**Responsibilities**: App = human workspace; SDK = repeatable model orchestration; Gemini = storyboard/code collaboration; Hyperframes = frames; EdgeTTS = synthetic voice; FFmpeg = timing, encoding and mixing. A free online speech endpoint is not a production service with an SLA.


## Paste into Copilot App

```text
Act as science editor and video engineer. Use the existing Hyperframes + EdgeTTS + GitHub Copilot SDK engine to review the three science storyboards: six five-second shots, accurate astronomy for everyone, matched narration/captions, explicit time compression and non-scale geometry. Report your review, then use gemini-4-neon via SDK to make an English draft, review it and render it. Artemis II is not a landing; orbit and the lunar surface are not free of gravity. Actually deliver three-language MP4, SRT, VTT and provenance metadata.
```

## Key-step screenshot

![Science aboard: the video engine](../../docs/assets/screenshots/lab-03.en.png)

This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.

## Acceptance checklist

- [ ] All three cuts are 30 seconds, 540×960, H.264 video plus AAC speech.
- [ ] Captions match narration; translations are correct and equivalent.
- [ ] Explain six science concepts and six component responsibilities.

## If you get stuck

EdgeTTS 403: confirm the verified 7.4.2 dependency and connectivity; do not bypass access restrictions. If still blocked, use cached examples and record it. Long speech fails explicitly: shorten it, never truncate or substitute fake silence. Missing CJK: check the bundled Noto subset.

## Playable deliverables

[MP4](../../docs/media/science.en.mp4) · [SRT](../../docs/media/science.en.srt) · [VTT](../../docs/media/science.en.vtt) · [Metadata](../../docs/media/science.en.json) · [Storyboard](../../content/plans/science.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/science.en.jpg" src="../../docs/media/science.en.mp4"></video>


---

[Next mission](../04-cinematic-mission/README.en.md)
