# MOONSHOT teaching decks / 三語教學簡報

Each language contains **31 fully written slides and presenter notes**, including a technical appendix.
每種語言均有 31 頁完整內容與技術附錄。每种语言均有 31 页完整内容与技术附录。

| Language | Browser presentation | Editable source |
|---|---|---|
| English (default) | [31 slides](moonshot.en.html) | [Markdown](moonshot.en.md) |
| 简体中文 | [31 slides](moonshot.zh-CN.html) | [Markdown](moonshot.zh-CN.md) |
| 繁體中文 | [31 slides](moonshot.zh-TW.html) | [Markdown](moonshot.zh-TW.md) |

Use the arrow keys or on-screen controls. The HTML decks can be printed from a browser.
**AI Genius PowerPoints have been created locally**, with 31 slides, editable technical diagrams,
native duration charts, six real experiment screenshots and native fade transitions,
speaker notes, the requested Kinfey Lo / Solution Engineer cover and the supplied photo.
The original template, masters, themes and classification metadata are preserved.
Content pages use the template's original **DARK MODE** text/image layouts and AI Genius artwork,
not a separate plain-white design. Both Chinese PPTX decks explicitly use **Microsoft YaHei**
for slide text, chart labels and presenter notes. The local Mac preview substitutes an existing
CJK font when YaHei is unavailable; no system font software has been installed.
**Public PPTX downloads are pending template publication permission**: the supplied
template has an active sensitivity label whose classification could not be identified.
Neither the private template nor the speaker photo is committed to this repository.

AI Genius 三語 PPTX 已於本機完成，包含主講人資訊與提供的照片；公開下載待確認模板標籤與發佈權限。
AI Genius 三语 PPTX 已在本机完成，包含主讲人信息与提供的照片；公开下载待确认模板标签与发布权限。

## Local rebuild

Use an authorized local template and speaker photo. No Microsoft sign-in or upload is required.

```bash
.venv/bin/python tools/export_pptx.py --template /path/to/AIGenius-ShipWithAI.pptx \
  --portrait /path/to/speaker.jpg --output /path/to/private-output
```

Only publish the generated decks after confirming the template's publication permissions.
