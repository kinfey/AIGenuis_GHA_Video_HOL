# 05 · 2046: life beyond Earth

[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [Back to overview](../../README.en.md)

**10 minutes · Writer / final acceptance**

## Mission objective

Tell an amusing story about 2046 while preserving science boundaries and completing acceptance.

## Step by step

1. **Minutes 0–2 | Writers' room.** The story baseline is 2026; twenty years later is **2046**. Paste the prompt and choose a family-friendly “coffee, stay in your cup” comedy, not a technology forecast.
2. **Minutes 2–4 | Fact versus fiction.** Inspect the future storyboards. Lunar low gravity still makes you land; orbital microgravity belongs to a different scene. About 1.3 seconds is one-way Earth–Moon light time, excluding network processing. The base, greenhouse and lifestyle are speculative.
3. **Minutes 4–7 | Final cut.** Generate/review a future SDK draft, then render your selected language. Compare the three completed examples; rebuild all if time allows. Inspect the coffee/low-gravity scene transitions.
4. **Minutes 7–9 | Producer acceptance.** Run `npm run check`. Open 12 MP4s, subtitles, storyboards, provenance and teaching-deck links. Check the mobile portrait layout and language switches. Save personal edits separately from the course baseline.
5. **Minutes 9–10 | One-sentence debrief.** Each team completes “We did not just ask for video; we built a ___ production process.” Name the film and one remaining human-review risk. Browser checklist progress stays local; it is not uploaded.

```bash
npm run plan -- --project future --lang en
.venv/bin/python engine/render.py --project future --lang en
npm run check
```

After-class extensions are not part of the 60-minute requirement: licensed footage, new scenes, a different speech service, or CI batch rendering.


## Paste into Copilot App

```text
Act as a science-fiction comedy writer. Starting from 2026, create a 30-second, three-language 9:16 story about space life in 2046 with our Gemini 4 Neon + Hyperframes + EdgeTTS + GitHub Copilot SDK engine. Six five-second scenes: sealed coffee, lunar hopping, greenhouse, communication delay, goodnight Earth. Distinguish orbital microgravity from lunar low gravity, label speculative technology as fiction, keep captions/narration aligned, and use original music. Actually render and inspect the output, not just a proposal.
```

## Key-step screenshot

![2046: life beyond Earth](../../docs/assets/screenshots/lab-05.en.png)

This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.

## Acceptance checklist

- [ ] 2046 is explicitly fiction, not a promise.
- [ ] Viewers can distinguish lunar low gravity and orbital microgravity.
- [ ] All five stations, localized assets and final delivery links are accessible.

## If you get stuck

Too much story? Keep one joke and six short sentences rather than extending shots. If humor conflicts with science, label fantasy instead of compromising basic facts.

## Playable deliverables

[MP4](../../docs/media/future.en.mp4) · [SRT](../../docs/media/future.en.srt) · [VTT](../../docs/media/future.en.vtt) · [Metadata](../../docs/media/future.en.json) · [Storyboard](../../content/plans/future.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/future.en.jpg" src="../../docs/media/future.en.mp4"></video>


---

[Back to overview](../../README.en.md)
