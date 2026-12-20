# 04 · 用電影鏡頭呈現探月任務：選擇風格

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [工作坊總覽](../../README.zh-TW.md)

**12 分鐘 · 將你的創作偏好寫成可重複使用的指示，再把兩個章節串成一支一分鐘的短片。**

在實作 3 中，你決定了旁白要說什麼。現在，你要決定怎麼說，以及給配樂留多少時間。實作 5 還會用到這些偏好。

## 建立風格技能

在 **production-engine** 分支上建立新的工作階段。讓 **New worktree** 保持關閉，這樣就能繼續使用實作 3 的檔案。

觀看一段 [NASA 的 Artemis II 動畫](https://www.youtube.com/watch?v=Ke6XX8FHOHM)，記下你喜歡的一個細節和它出現的時間。若無法播放，可以告訴 Copilot 你自己的想法，並說明這不是影片中的內容。

[Artemis II](https://www.nasa.gov/mission/artemis-ii/) 是一次飛掠月球的任務。第二章中的登月情節是虛構的。

將下方整段內容當作一則訊息傳送。Copilot 只需建立 `SKILL.md`。

## 在 Copilot 中傳送以下提示詞

```text
只建立 .github/skills/reference-style/SKILL.md。從第一個單獨占一行的 --- 開始，將直到訊息結尾的內容原樣儲存。不要執行技能。說明每個輸入項目的用途以及省略時會怎樣。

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

檢閱儲存的檔案。依序分別傳送以下命令：

```text
/skills reload
```

```text
/skills
```

確認清單中有 `reference-style` 和 `produce-video`。

## 選擇風格

```text
請使用 reference-style，參考 https://www.youtube.com/watch?v=Ke6XX8FHOHM 。問我喜歡哪些細節，想改哪些地方。
```

告訴 Copilot 你記下的時間和喜歡那個片段的原因。例如，你可以要求在抵達前縮短旁白，留點時間聽配樂。檢閱風格指示，提出修改意見。核准後，確認 Copilot 已將指示儲存到 `work/style.md`。

## 製作第二章

```text
請使用 produce-video，選擇 cinematic 專案，依照 work/style.md 的指示接續修訂後的科普故事，不要重複開場白。解釋太空船如何減速，想像一次月球著陸，並呈現月球引力如何影響太空人跳躍。製作英語、簡體中文和繁體中文三個版本。
```

逐一檢閱分鏡腳本，再決定是否核准。播放三個版本中的同一個鏡頭。你能聽出所選風格帶來的變化嗎？

## 串接兩個英語章節

檢查每個英語 MP4 是否都有配套的 SRT 和 VTT 檔案。如果到了第 48 分鐘還缺少章節，請查看下方的解決方法。

```text
請執行 engine/recap.py，先用修訂後的英語版 science MP4，再用新製作的英語版 cinematic MP4。如果找到多個版本，先問我用哪一個。使用 --output-dir work/recap。開啟 work/recap/recap.mp4。
```

## 檢查結果

- [ ] 從 00:30 前開始播放，看看兩個章節如何銜接。確認故事是否連貫、字幕是否同步、配樂是否蓋過旁白。短片應在 01:00 結束。

## 遇到問題時

如果缺少章節，請從[實作 3 英語版](../03-science-engine/README.md)或[實作 4 英語版](../04-cinematic-mission/README.md)下載對應的 MP4、SRT 和 VTT。保留配套檔名，放在 `work/examples/`，告訴 Copilot 使用哪個檔案。範例會重複發射場景，請標為片長測試範例。

## 預先算繪的範例

[MP4](../../docs/media/cinematic.zh-TW.mp4) · [SRT](../../docs/media/cinematic.zh-TW.srt) · [VTT](../../docs/media/cinematic.zh-TW.vtt) · [JSON](../../docs/media/cinematic.zh-TW.json) · [Storyboard](../../content/plans/cinematic.zh-TW.json)

<video controls playsinline preload="none" width="270" poster="../../docs/media/cinematic.zh-TW.jpg" src="../../docs/media/cinematic.zh-TW.mp4"></video>

[Original score / 原创配乐 / 原創配樂](../../docs/media/original-score.wav)

---

[下一個實作](../05-space-life-2046/README.zh-TW.md)
