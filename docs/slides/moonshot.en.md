# 01 · MOONSHOT.

- Build an AI video team with GitHub Copilot App.
- A 60-minute, five-mission hands-on workshop.
- One story. Three languages. Real deliverables.

**Presenter notes / 講師備註 / 讲师备注:** Open the completed screening room before explaining the tools.

---

# 02 · Today, deliver a film—not a promise.

- A 30-second vertical lunar journey, with speech and captions.
- Scientific review and a cinematic second cut.
- A reproducible engine and a playful story about 2046.

**Presenter notes / 講師備註 / 讲师备注:** Ask participants what would count as a finished video; require an actual playable file.

---

# 03 · What is GitHub Copilot App?

- A desktop workspace for agent-assisted work in repositories and local folders.
- Describe an outcome; the agent can inspect files, propose changes and run approved tools.
- Keep context, artifacts and iteration in one working session.

**Presenter notes / 講師備註 / 讲师备注:** Show the official quickstart. Product availability and interface can vary by account and release.

---

# 04 · More than another chat window.

- Web chat helps discuss ideas; this workshop needs persistent files and execution.
- IDE tools center on editing code; the App can organize a complete production task.
- CLI/SDK power automation; the App is the human-facing workspace.

**Presenter notes / 講師備註 / 讲师备注:** These are complementary surfaces, not claims that one product replaces every editor.

---

# 05 · Not just for programmers.

- Educators can turn a fact-checked lesson into an explainer.
- Designers can iterate on motion, timing and typography.
- Communicators can localize narration and deliver audience-ready media.

**Presenter notes / 講師備註 / 讲师备注:** Code is one means of production. Domain expertise, judgment and acceptance still belong to people.

---

# 06 · Meet the production crew.

- Producer + director: audience, objective, schedule and point of view.
- Science editor + writer: trustworthy facts and clear storytelling.
- Motion, voice and quality: frames, localization and verifiable output.

**Presenter notes / 講師備註 / 讲师备注:** One participant can play several roles; teams can divide them without spawning additional agents.

---

# 07 · Human → model → tools → evidence.

- The human defines the brief, constraints and acceptance criteria.
- Gemini drafts and edits; SDK makes the interaction repeatable.
- Hyperframes, EdgeTTS and FFmpeg produce files that we inspect.

**Presenter notes / 講師備註 / 讲师备注:** Do not equate an assistant's confident message with completed production.

---

# 08 · The 60-minute flight plan.

- 00–10 setup; 10–18 first prompt; 18–35 science engine.
- 35–50 cinematic reference and original score; 50–60 future life.
- Use completed examples when installation or service latency exceeds a timebox.

**Presenter notes / 講師備註 / 讲师备注:** Account approvals and first-time downloads cannot be guaranteed to fit ten minutes. State which outputs were rebuilt live.

---

# 09 · Mission 01 / prepare the studio.

- Install/sign in to Copilot App and open this repository root.
- Check Python 3.11+, Node 22.19+, ffmpeg/ffprobe, Chrome and CLI.
- Install pinned project dependencies and inspect the SDK model list.

**Presenter notes / 講師備註 / 讲师备注:** All commands are requested through the App. Windows uses .venv\Scripts\python.exe; macOS/Linux .venv/bin/python.

---

# 10 · Permissions are a production decision.

- Review system changes, dependency downloads and tool commands.
- Never paste tokens, private media or unauthorized voice samples.
- SDK sends story text; EdgeTTS sends narration to its online service.

**Presenter notes / 講師備註 / 讲师备注:** No Microsoft 365 account is needed for video production. Do not silently substitute models or services.

---

# 11 · Mission 01 / acceptance.

- Run engine/doctor.py and inspect real results.
- Confirm gemini-4-neon is actually available to the account.
- Locate chat, model picker, file inspection, permissions and browser.

**Presenter notes / 講師備註 / 讲师备注:** The included screenshots show our real inspection pages, not fabricated App controls.

---

# 12 · Mission 02 / the original prompt.

- 生成一個火箭發射登月的 30 秒視頻，用第一視覺的方式構建一個火箭登月過程的動畫版本9: 16視頻
- Select Gemini 4 Neon and preserve the first response.
- If necessary, ask it to actually execute a local animation and save MP4.

**Presenter notes / 講師備註 / 讲师备注:** English meaning: create a 30-second first-person animated rocket journey to a lunar landing in 9:16. Preserve the requested original wording.

---

# 13 · A model response is not a video file.

- Code, a storyboard and a rendered MP4 are different artifacts.
- Here Gemini plans/edits; local tools draw deterministic animation.
- No native video-generation endpoint is claimed or invoked.

**Presenter notes / 講師備註 / 讲师备注:** When the first attempt stalls, use the openly labelled baseline recipe rather than fabricating a native-video result.

---

# 14 · Review the first cut.

- Check 30 seconds, 9:16 and the first-person cockpit.
- Ask what is observed, assumed and still unverified.
- Turn “make it better” into science, voice, caption and language requirements.

**Presenter notes / 講師備註 / 讲师备注:** A deliberately loose prompt teaches why a production brief and quality gates matter.

---

# 15 · Mission 03 / build the engine.

- JSON storyboard → reviewed science → localized narration.
- Hyperframes seeks deterministic HTML Canvas scenes frame by frame.
- FFmpeg aligns six voice clips and encodes the final MP4.

**Presenter notes / 講師備註 / 讲师备注:** Open director.mjs, render.py and player.js; trace responsibilities rather than teaching every line.

---

# 16 · Six shots. Five seconds each.

- Ignition → orbit → transfer → approach → descent → arrival.
- Each scene stores title, narration, caption and duration.
- One text source drives speech, burned-in captions and subtitle files.

**Presenter notes / 講師備註 / 讲师备注:** Review model output before rendering. Edit a sentence and predict which artifacts will change.

---

# 17 · Science is a design constraint.

- Thrust exchanges momentum; orbit needs sideways speed; coasting is possible.
- The Moon averages 384,400 km away; real journeys take days.
- Vacuum carries no sound; lunar surface gravity is about 1/6 Earth's.

**Presenter notes / 講師備註 / 讲师备注:** Mass does not shrink. Our fictional landing uses time compression and non-scale geometry. Cite NASA Moon facts.

---

# 18 · GitHub Copilot SDK / the coordinator.

- Discover supported models; explicitly request gemini-4-neon.
- Ask for a six-scene JSON draft with machine-checked structure.
- Disable tools in the draft session; save provenance and review facts.

**Presenter notes / 講師備註 / 讲师备注:** Run npm run plan -- --project science --lang en. Unavailable models and invalid JSON fail explicitly.

---

# 19 · Hyperframes / the frame engine.

- HTML/CSS/Canvas are editable composition source.
- Every visible state is a deterministic function of timeline time.
- A seekable timeline becomes a 540×960, 24 fps video.

**Presenter notes / 講師備註 / 讲师备注:** No wall-clock timers or unseeded random motion. Local font files preserve CJK glyphs across machines.

---

# 20 · EdgeTTS / one story, three voices.

- zh-CN: Xiaoxiao; zh-TW: HsiaoChen; English: Aria.
- Generate one clip per shot, then pad each to five seconds.
- Shorten overlong copy instead of truncating speech.

**Presenter notes / 講師備註 / 讲师备注:** EdgeTTS is an unofficial online client, not a guaranteed production SLA. Never replace failed speech with silent success.

---

# 21 · Acceptance is measurable.

- 30 seconds; 540×960; H.264 video and AAC audio.
- Six aligned subtitle cues; readable text inside the safe area.
- Check every language and record real renderer/voice provenance.

**Presenter notes / 講師備註 / 讲师备注:** Use ffprobe, the verification script and human playback. Passing format checks does not prove narration is scientifically correct.

---

# 22 · Mission 04 / watch the NASA reference.

- Artemis II to the Moon: Launch to Splashdown is a lunar-flyby reference.
- It is not a landing; our landing remains fictional.
- If you cannot watch or listen, do not invent shot or music analysis.

**Presenter notes / 講師備註 / 讲师备注:** Open https://www.youtube.com/watch?v=Ke6XX8FHOHM. Repository production verified metadata, not a shot-by-shot/auditory analysis.

---

# 23 · Reference is not replication.

- Learners record actual timecodes, framing, pacing and negative space.
- Our independent direction: chapters, cool HUD, quiet coasting, arrival.
- Do not copy the source's sequence, footage, narration or insignia.

**Presenter notes / 講師備註 / 讲师备注:** Separate observation, verified metadata, and new creative choices in the style brief.

---

# 24 · An original score, not a ripped soundtrack.

- This workshop synthesizes its own chord/arpeggio ambient cue.
- Music recedes during coasting; narration remains intelligible.
- External music needs a documented license before publication.

**Presenter notes / 講師備註 / 讲师备注:** NASA hosting does not automatically clear third-party music. Never extract the YouTube soundtrack.

---

# 25 · Mission 05 / good morning, 2046.

- Sealed coffee in orbit; low-gravity hopping on the Moon.
- A fictional greenhouse; about 1.3 seconds of one-way light time.
- Label the future as fiction, not a promised technology roadmap.

**Presenter notes / 講師備註 / 讲师备注:** Twenty years after our 2026 story baseline is 2046. Orbital microgravity and lunar low gravity are not interchangeable.

---

# 26 · Architecture / from brief to encoded file.

- Copilot SDK returns a draft; a human approves the scientific story.
- Hyperframes renders Canvas frames; EdgeTTS synthesizes narration separately.
- FFmpeg joins frames, voice and original music; verification inspects the actual MP4.

**Presenter notes / 講師備註 / 讲师备注:** Trace engine/director.mjs → engine/render.py → engine/player.js. The model does not directly generate video pixels.

---

# 27 · SDK contract / fail before rendering.

- Require six scenes, each with title, narration, caption and duration=5.
- Model discovery and JSON validation fail explicitly; no silent model fallback.
- Record the requested model and draft provenance, then review the story.

**Presenter notes / 講師備註 / 讲师备注:** Explain listModels, createSession, sendAndWait and disconnect. Draft-session tools are disabled; JSON structure is not a science guarantee.

---

# 28 · Deterministic timing / 720 frames.

- 30 seconds × 24 fps = 720 frames; each five-second shot contains 120 frames.
- The hf-seek event determines Canvas state from timeline time, not wall-clock timers.
- A repeatable timeline lets reviewers seek, compare and rerender exact frames.

**Presenter notes / 講師備註 / 讲师备注:** The chart shows the specified six equal shot durations, not fabricated measured performance. Inspect player.js and the paused GSAP timeline.

---

# 29 · Audio graph / align without cutting words.

- EdgeTTS generates one clip per scene in the selected language at +15%.
- Reject required atempo speed above 1.4; shorten copy, then pad each clip to five seconds.
- Mix the project's original score with narration, and encode AAC.

**Presenter notes / 講師備註 / 讲师备注:** Explain voice selection, duration inspection, atempo and apad. Network speech failure is an explicit error, not silent audio.

---

# 30 · Delivery proof / inspect the real artifact.

- ffprobe checks 30 seconds, 540×960, 24 fps, H.264 and AAC.
- Compare the six SRT/VTT cues, narration and burned-in captions in every language.
- Store storyboard/video SHA-256 hashes; human playback still checks scientific accuracy.

**Presenter notes / 講師備註 / 讲师备注:** Use the real science inspection screenshot and docs/evidence/verification.json. Hash equality proves provenance, not artistic or scientific quality.

---

# 31 · Mission complete / take the studio home.

- Deliver videos, captions, reviewed storyboards and provenance.
- Use the three-language guides and website to reproduce the pipeline.
- Human judgment turns generated material into a responsible story.

**Presenter notes / 講師備註 / 讲师备注:** Debrief: name one remaining human-review risk. Future extensions are not required within the sixty-minute session.
