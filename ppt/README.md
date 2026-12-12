# AI Genius video-production presentations

The canonical PowerPoint files are stored in this directory. **English is the default.**
Each deck contains **31 slides**, editable technical diagrams and charts, first-party
product marks, six real experiment screenshots, presenter notes and native fade transitions.

| Language | Download PowerPoint | GitHub Pages |
|---|---|---|
| English | [PPTX](moonshot.en.pptx?raw=true) | [Download](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/ppt/moonshot.en.pptx) |
| 简体中文 | [PPTX](moonshot.zh-CN.pptx?raw=true) | [下载](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/ppt/moonshot.zh-CN.pptx) |
| 繁體中文 | [PPTX](moonshot.zh-TW.pptx?raw=true) | [下載](https://kinfey.github.io/AIGenuis_GHA_Video_HOL/ppt/moonshot.zh-TW.pptx) |

The supplied AI Genius cover and dark content master are retained. Chinese text and chart
labels specify Microsoft YaHei. Screenshots use an independent column and preserve the
complete image; product marks retain their original proportions. The original template and
standalone speaker photo are not committed.

三語新版各 31 頁，採用 AI Genius 深色母版、微軟雅黑、獨立截圖欄與官方產品標誌。
三语新版各 31 页，采用 AI Genius 深色母版、微软雅黑、独立截图栏与官方产品标志。

## Rebuild

```bash
node tools/render_brand_assets.mjs
.venv/bin/python tools/export_pptx.py --template /path/to/AIGenius-ShipWithAI.pptx \
  --portrait /path/to/speaker.jpg --output ppt
.venv/bin/python tools/build_curriculum.py
.venv/bin/python tools/build_slides.py
.venv/bin/python tools/build_site.py
```

`presentations.json` records the file hashes, template provenance and retained classification
metadata. Pages copies these canonical files into its build artifact; duplicate PPTX binaries
are not committed under `docs/`. See [product-mark sources](../docs/assets/brands/SOURCES.md).
