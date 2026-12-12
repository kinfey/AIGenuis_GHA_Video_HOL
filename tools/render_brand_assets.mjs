import { chromium } from "playwright";
import { createHash } from "node:crypto";
import { mkdir, writeFile, readFile } from "node:fs/promises";

const dir = "docs/assets/brands";
const sources = [
  { id: "copilot", product: "GitHub Copilot", type: "svg", license: "MIT; GitHub trademark",
    url: "https://raw.githubusercontent.com/primer/octicons/main/icons/copilot-24.svg" },
  { id: "gemini", product: "Google Gemini", type: "png", license: "Google trademark; product identification only",
    url: "https://www.gstatic.com/lamda/images/gemini_sparkle_4g_512_lt_f94943af3be039176192d.png" },
  { id: "hyperframes", product: "Hyperframes", type: "svg", license: "Apache-2.0 project; owner trademark",
    url: "https://raw.githubusercontent.com/heygen-com/hyperframes/main/docs/logo/dark.svg" },
  { id: "ffmpeg", product: "FFmpeg", type: "png", license: "FFmpeg project mark; product identification only",
    url: "https://ffmpeg.org/img/ffmpeg3d_white.png" },
];
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
await mkdir(dir, { recursive: true });
let browser;
const records = [];
try {
  browser = await chromium.launch({ channel: "chrome", headless: true });
  const page = await browser.newPage({ viewport: { width: 900, height: 900 }, deviceScaleFactor: 2 });
  await page.route(/^https?:/, route => route.abort());
  for (const source of sources) {
    const response = await fetch(source.url);
    if (!response.ok) throw new Error(`Official asset download failed: ${source.url} (${response.status})`);
    const bytes = Buffer.from(await response.arrayBuffer());
    await writeFile(`${dir}/${source.id}.${source.type}`, bytes);
    if (source.type === "svg") {
      let svg = bytes.toString("utf8");
      if (!svg.includes("<svg") || /<script\b|<foreignObject\b/i.test(svg))
        throw new Error(`Unexpected executable content in official SVG: ${source.id}`);
      if (source.id === "copilot") svg = svg.replace("<svg", '<svg style="fill:#EDF4F8;color:#EDF4F8"');
      await page.setContent(`<style>body{margin:0;background:transparent}img{display:block;width:640px;height:auto}</style>
        <img alt="${source.product}" src="data:image/svg+xml;base64,${Buffer.from(svg).toString("base64")}">`);
      await page.locator("img").evaluate(img => img.decode());
      await page.locator("img").screenshot({ path: `${dir}/${source.id}.png`, omitBackground: true });
    }
    const rendered = await readFile(`${dir}/${source.id}.png`);
    records.push({ ...source, sourceSha256: digest(bytes), renderedSha256: digest(rendered),
      rendering: source.type === "svg" ? "Chrome SVG rasterization, original geometry retained" : "Original first-party PNG" });
  }
  await writeFile(`${dir}/brands.json`, JSON.stringify({ purpose: "Identify referenced products; no endorsement implied", sources: records }, null, 2) + "\n");
  const license = await fetch("https://raw.githubusercontent.com/primer/octicons/main/LICENSE");
  if (!license.ok) throw new Error("Octicons license download failed");
  await writeFile(`${dir}/OCTICONS-LICENSE.txt`, await license.text());
  console.log("Prepared four first-party product marks with source URLs and hashes.");
} finally {
  await browser?.close();
}
