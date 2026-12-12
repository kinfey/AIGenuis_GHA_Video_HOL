# Product marks

These assets identify the products discussed in this educational workshop.
They do not imply sponsorship or endorsement and are not original workshop artwork.
Original proportions are preserved; the Copilot glyph uses a light foreground on dark slides.

| Product | First-party source | Rights |
|---|---|---|
| GitHub Copilot | [Primer Octicons](https://github.com/primer/octicons/blob/main/icons/copilot-24.svg) | [MIT icon license](OCTICONS-LICENSE.txt); GitHub marks remain trademarks |
| Google Gemini | [Google-hosted Gemini sparkle](https://www.gstatic.com/lamda/images/gemini_sparkle_4g_512_lt_f94943af3be039176192d.png), linked by [Gemini](https://gemini.google.com/) | Google trademark, used only to identify the Gemini model family |
| Hyperframes | [Official project dark wordmark](https://github.com/heygen-com/hyperframes/blob/main/docs/logo/dark.svg) | Apache-2.0 project; owner retains trademark rights |
| FFmpeg | [Official website mark](https://ffmpeg.org/img/ffmpeg3d_white.png) | FFmpeg project mark, used only for product identification |

`brands.json` records the exact source and rendered-file SHA-256 hashes.
EdgeTTS and GitHub Copilot SDK do not receive invented independent logos.
The SDK uses the Copilot family glyph; EdgeTTS is identified by editable text.

Rebuild the PNG versions without installing an SVG renderer:

```bash
node tools/render_brand_assets.mjs
```
