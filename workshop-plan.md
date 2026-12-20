# AI Video Studio: From Creative Ideas to Automated Workflows

**Episode 2 · Connect the Tools · 60 minutes · Five labs · Seven slides**

You'll take a request from a first attempt to a repeatable production workflow in GitHub Copilot App. You'll create two skills, use them to make a 60-second technical recap and try the same process with a new story. [Start the workshop](README.md).

## Seven slides for the walkthrough

Each time includes the slide and the hands-on activity. The first two minutes are part of Lab 1.

| Time | Slide | What you'll see | What you'll try |
|---|---|---|---|
| 00–02 | 1. From a prompt to a finished film | One [NASA fact](https://science.nasa.gov/moon/facts/), a storyboard row and the corresponding frame from a labelled example. | Pick a fact to follow through the script, voiceover and subtitles. |
| 02–10 | 2. How does Copilot know what to use? | The `instructions` field in [starter configuration](tools/starter-instructions.yml), the [environment-check skill](.github/skills/environment-check/SKILL.md) and your setup report. | [Check your setup](labs/01-environment-check/README.md). Review the proposed changes, approve only what you need and choose an available SDK model. |
| 10–18 | 3. What happens with just a prompt? | Three columns: what Copilot explained, what it ran and what it produced. | [Try the simple request](labs/02-first-launch/README.md). Note which tools Copilot found and where it needed help. Try the follow-up only if it fails, then use the local example if needed. |
| 18–30 | 4. Repeat the same request with a skill | Two runs of the same lunar landing request. | [Create `produce-video`](labs/03-science-engine/README.md) and try it in a fresh session. Compare tools, approvals, results, checks, extra help and time. |
| 30–38 | 5. Change the copy, keep the process | The same science scene in English, Simplified Chinese and Traditional Chinese. | Include your NASA fact. Revise the coasting line, approve the English cut, then simplify orbit and compare the three versions. |
| 38–50 | 6. Which creative choices carry over? | A timecode, a preference, a style instruction and the two chapters on one timeline. | [Create `reference-style`](labs/04-cinematic-mission/README.md). Apply `work/style.md` to the second chapter. Play across the 30-second join in the English recap. |
| 50–60 | 7. A new story in Video Studio | The canvas, a revised coffee line and the finished *Life beyond Earth* video. | [Run the dynamic workflow](labs/05-space-life-2046/README.md). Identify the decision that starts rendering and the file that carries your approved words into the video. |

## How the pieces fit together

The Microsoft Copilot Harness uses the repository instructions in `.github/github-app.yml` after you accept the configuration. `environment-check` is the only workshop skill supplied at the start. A skill mentioned in a lab isn't available until its `.github/skills/<name>/SKILL.md` exists.

**Create one worktree for all five labs.** Keep the guide open in a separate browser. In GitHub Copilot App, choose **Add from URL** and paste `https://github.com/kinfey/AIGenuis_GHA_Video_HOL.git`. Turn on **New worktree** and select **Branch → production-engine** before sending the Lab 1 prompt.

Start each subsequent session by sending [`/clear`](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands) in that worktree. Save notes outside the worktree first. This clears the transcript while keeping your files and dependencies. Don’t use `/spawn` or fork the conversation.

| Session | Lab | What to do |
|---|---|---|
| 1 | 1 | Install once. Keep `.venv`, `node_modules`, `work/model.txt` and `work/setup.html`. |
| 2 | 2 | Send only the plain request. Record the first result before giving hints. Move outputs, caches and notes outside the checkout. |
| 3 | 3 | Check for leftover edits. Create the skill, reload it and confirm it appears. |
| 4 | 3 | Repeat the request with only the skill prefix added. Keep the App and SDK models, mode and permissions unchanged. Compare the runs before making the science video. |
| 5 | 4–5 | Create the style skill and finish the recap. Add Video Studio only when starting Lab 5. |

After saving each skill, send `/skills reload` and then `/skills` separately. Confirm its name appears before using it. [Reloading a skill](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/slash-commands) doesn't require a new session. The fresh sessions keep earlier conversations out of the comparison. Both attempts can inspect the same engine, so either may succeed.

### From request to approval

`produce-video` requires only a request. You can also supply source notes, a project, languages and style instructions. If you omit the project, the skill selects the closest existing animation. It uses your language if supported and otherwise defaults to English.

```mermaid
flowchart LR
    A[Request and optional notes] --> B[director.mjs drafts six scenes]
    B --> C{Review storyboard}
    C -->|Revise| B
    C -->|Cancel| X[Stop]
    C -->|Approve| D[render.py reads approved JSON]
    D --> E[EdgeTTS narration]
    D --> F[player.js and Hyperframes animation]
    D --> G[SRT and VTT subtitles]
    E --> H[FFmpeg mixes and encodes]
    F --> H
    G --> I[Verify and play the result]
    H --> I
```

The [director](engine/director.mjs) revises text, while [the player](engine/player.js) draws programmed scenes. Changing the words doesn't create new visuals. Only an explicit request to create a new project should lead Copilot to add a brief, storyboard, validation and animation.

### Two chapters, one technical recap

The first chapter explains the journey to the Moon. The second explores a hypothetical descent and landing. [Artemis II](https://www.nasa.gov/mission/artemis-ii/) is a lunar flyby. Use the NASA film as a reference only and keep the project's original score.

The [recap script](engine/recap.py) combines the two approved English cuts and shifts the second chapter's subtitles by 30 seconds. Check `work/recap/recap.mp4` at the join and at 01:00. A pre-rendered example can demonstrate timing, but it won't contain your revised story.

### Lab 5: Life beyond Earth

The [Video Studio extension](.github/extensions/video-studio/extension.mjs) registers the `video-production` dynamic workflow. It calls the existing director, silent preview and renderer without loading either skill. The canvas accepts a brief, optional source notes and an optional style file. If no animation matches, you can ask Copilot to extend the player, director and renderer and register the new animation in `engine/animations.json`. You still approve the storyboard separately.

| Time | In the canvas | What to look for |
|---|---|---|
| 50–52 | Download [Video Studio](docs/assets/video-studio.zip) and give Copilot the ZIP path in the Lab 5 prompt. Review the files before approving installation. Copilot then reloads the extension and opens the canvas. | Check the model from `work/model.txt`. To reuse Lab 4’s style, enter `work/style.md` and select **Load style**. |
| 52–53 | Enter the 2046 comedy request and start the workflow. | The draft uses the existing `future` project. |
| 53–55 | Ask for a funnier coffee line and compare the two versions. | The workflow waits for your decision. Cancelling ends the run without rendering. |
| 55–58 | Approve the latest storyboard. | Follow **Render** and **Check** in the canvas. The App's **Workflows** panel also shows run status. |
| 58–60 | Play the MP4 and open the subtitle files. | Find your revised line. Which steps would stay the same for a different story? |

## Workshop rehearsal checklist

Checked items record completed reviews or simulations. They don't establish that every online service will work in a live session.

- [x] After committing the full workshop, run `python3 tools/build_starter.py` from the full branch. It creates or updates only the local `production-engine` branch using an allowlist from `HEAD`. The initial commit has no parent, so a single-branch clone has no teaching history. Never merge the starter into `main`.
- [ ] Confirm `production-engine` is published on GitHub. Rehearse **Add from URL → New worktree → Branch → production-engine** with a fresh local project. Check that `/clear` keeps the same worktree, dependencies and model file. The worktree excludes the guides, but the repository can still contain `main` and its history.

- [x] Ask `write-like-me` to review the English guides for natural language, prompt placement and missing steps. Compare its findings with the generated pages and controls.
- [x] Have a first-time participant subagent follow the English guides without extra coaching. It prepared local compositions and joined sample chapters. It simulated model access, skill reload, translation and approval.
- [x] Have a second subagent follow both Chinese versions, including unavailable Gemini, failed rendering, an inaccessible reference and cancellation.
- [x] Apply the feedback and recheck the generated Markdown, prompt files, Pages navigation and equivalent instructions across all three languages.
- [x] Test missing prerequisites, draft revision, stale approval, cancellation and the handoff of only the latest approved file with offline fixtures.
- [x] Load the project extension in the App, confirm both registrations, open the canvas and check its status. Exercise a simulated run in a narrow browser window.
- [x] Assemble two local example cuts. Check 60 seconds, 1,440 frames at 24 fps, audible audio and 12 subtitle cues ending at 01:00.
- [ ] Rehearse all five labs in a clean local App session with a real account. Confirm skill discovery after `/skills reload`, model selection and speech access. Use only approved public inputs.
- [ ] Time the live multilingual renders, confirm the canvas revision reaches the finished video and listen across the recap join. Record any steps that need examples to stay within 60 minutes.
