# MOONSHOT teaching decks / 三語教學簡報

Each language contains **31 fully written slides and presenter notes**, including a technical appendix.
每種語言均有 31 頁完整內容與技術附錄。每种语言均有 31 页完整内容与技术附录。

| Language | Browser presentation | PowerPoint | Editable source |
|---|---|---|---|
| English (default) | [31 slides](moonshot.en.html) | [PPTX](../../ppt/moonshot.en.pptx?raw=true) | [Markdown](moonshot.en.md) |
| 简体中文 | [31 slides](moonshot.zh-CN.html) | [PPTX](../../ppt/moonshot.zh-CN.pptx?raw=true) | [Markdown](moonshot.zh-CN.md) |
| 繁體中文 | [31 slides](moonshot.zh-TW.html) | [PPTX](../../ppt/moonshot.zh-TW.pptx?raw=true) | [Markdown](moonshot.zh-TW.md) |

Use the arrow keys or on-screen controls. The HTML decks can be printed from a browser.
**Download the redesigned AI Genius PowerPoints from [`ppt/`](../../ppt/README.md)**,
with 31 slides, editable technical diagrams,
native duration charts, six real experiment screenshots and native fade transitions,
speaker notes, the requested Kinfey Lo / Solution Engineer cover and the supplied photo.
The original template, masters, themes and classification metadata are preserved.
Content pages use the template's original **DARK MODE** text/image layouts and AI Genius artwork,
not a separate plain-white design. Both Chinese PPTX decks explicitly use **Microsoft YaHei**
for slide text, chart labels and presenter notes. The local Mac preview substitutes an existing
CJK font when YaHei is unavailable; no system font software has been installed.
The revised deck uses three-card teaching layouts, consistent title/section spacing and a
dedicated screenshot column. Screenshot placement is applied after placeholder insertion,
so the template's full-page picture geometry cannot reappear and cover the text.
Product-introduction and architecture pages use [first-party product marks](../assets/brands/SOURCES.md);
key technical terms remain editable, with selective emphasis rather than rasterized text.
The generated decks are published at the user's direction, retaining the supplied
template's classification metadata. Neither the original template nor the standalone
speaker photo is committed to this repository.

AI Genius 三語 PPTX 已放入 `ppt/` 並提供下載，包含主講人資訊、照片、官方標誌與實驗截圖。
AI Genius 三语 PPTX 已放入 `ppt/` 并提供下载，包含主讲人信息、照片、官方标志与实验截图。

## Local rebuild

Use an authorized local template and speaker photo. No Microsoft sign-in or upload is required.

```bash
.venv/bin/python tools/export_pptx.py --template /path/to/AIGenius-ShipWithAI.pptx \
  --portrait /path/to/speaker.jpg --output ppt
```

Pages stages copies from the canonical `ppt/` directory; no duplicate binaries are committed in `docs/`.
