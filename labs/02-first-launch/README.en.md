# 02 · First launch: one prompt

[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [Back to overview](../../README.en.md)

**8 minutes · Director / model collaboration**

## Mission objective

Preserve a low-constraint first attempt and distinguish a real video from code or advice.

## Step by step

1. **Minutes 0–1 | Choose the director.** Select **Gemini 4 Neon** in the App model picker. If the account lacks access, stop that model request and record the reason.
2. **Minutes 1–3 | Give only the idea.** Paste the exact original prompt below, without adding science, captions, or music constraints. Observe whether you receive code, advice, or an executable plan. Only an existing, playable MP4 counts as video.
3. **Minutes 3–5 | Make it real.** If the agent has not executed anything, say: “Actually create an MP4 in this project, not just code. Local programmatic animation is acceptable. Save to work/first-attempt and do not call it native video generation.” If time is short, use the deterministic baseline recipe. The website baseline comes from that recipe; it is not misrepresented as native video from the raw prompt.
4. **Minutes 5–7 | Keep evidence.** Play the output inside the App. Check 30 seconds, 9:16, and the first-person cockpit window. Preserve the actual response/model name. Record sound, journey time, orbit and landing issues under “observed / assumed / to verify.”
5. **Minutes 7–8 | Review the cut.** Compare with the science example. Specify the next production brief: accurate public science, voice, captions, three languages, reproducibility. “Make it better” is not an acceptance criterion.

```bash
.venv/bin/python engine/render.py --project baseline --lang en
```

Use `zh-CN` or `zh-TW` for other languages. The original Chinese prompt is preserved verbatim as requested. English equivalent: “Create a 30-second, first-person animated rocket journey to a lunar landing in 9:16.”


## Paste into Copilot App

```text
生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
```

## Key-step screenshot

![First launch: one prompt](../../docs/assets/screenshots/lab-02.en.png)

This is a real browser capture of this workshop's outputs and inspection page, not a mock Copilot App interface. App controls can move between releases; use the official quickstart and the interface on your machine.

## Acceptance checklist

- [ ] Identify the real MP4 path, not only a success message.
- [ ] Verify 30 seconds, 9:16, first person, and an honest generation label.
- [ ] Identify at least two scientific or storytelling improvements.

## If you get stuck

Only code? Ask the agent to execute rendering and inspect with ffprobe. Model unavailable or waiting over two minutes? Play the baseline, label the live attempt incomplete, and never fabricate a model record.

## Playable deliverables

[MP4](../../docs/media/baseline.en.mp4) · [SRT](../../docs/media/baseline.en.srt) · [VTT](../../docs/media/baseline.en.vtt) · [Metadata](../../docs/media/baseline.en.json) · [Storyboard](../../content/plans/baseline.en.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/baseline.en.jpg" src="../../docs/media/baseline.en.mp4"></video>


---

[Next mission](../03-science-engine/README.en.md)
