import { chromium } from "playwright";
import { spawn } from "node:child_process";
import { mkdir } from "node:fs/promises";
import { resolve } from "node:path";

const root = resolve(".");
const server = spawn("python3", ["tools/serve.py", "--port", "8765"],
  { cwd: root, stdio: "ignore" });
let browser;
const out = resolve("docs/assets/screenshots");
const wait = ms => new Promise(r => setTimeout(r, ms));
try {
  for (let i = 0; i < 30; i++) {
    try {
      const response = await fetch("http://127.0.0.1:8765/zh-TW/");
      if (response.ok) break;
    } catch { /* The bounded readiness probe reports failure at navigation below. */ }
    await wait(200);
  }
  browser = await chromium.launch({ channel: "chrome", headless: true });
  await mkdir(out, { recursive: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1100 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  for (const lang of ["zh-TW", "zh-CN", "en"]) {
    for (let lab = 1; lab <= 5; lab++) {
      await page.goto(`http://127.0.0.1:8765/${lang}/studio-0${lab}.html`);
      await page.evaluate(() => document.fonts.ready);
      if (lab > 1) {
        await page.waitForFunction(() => document.querySelector("video").readyState >= 2);
        await page.locator("video").evaluate(video => { video.currentTime = 17.5; video.pause(); });
        await page.waitForFunction(() => {
          const video = document.querySelector("video");
          return !video.seeking && video.readyState >= 2 && Math.abs(video.currentTime - 17.5) < .1;
        });
        await page.locator("video").evaluate(async video => { video.muted = true; await video.play(); });
        await page.waitForFunction(() => document.querySelector("video").currentTime > 17.65);
        await page.locator("video").evaluate(video => { video.pause(); video.muted = false; });
        await page.waitForTimeout(400);
      }
      await page.screenshot({ path: `${out}/lab-0${lab}.${lang}.png` });
    }
    await page.goto(`http://127.0.0.1:8765/${lang}/`);
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: `${out}/home.${lang}.png`, fullPage: true });
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    if (overflow) throw new Error(`Desktop horizontal overflow: ${lang}`);
    const mobile = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await mobile.goto(`http://127.0.0.1:8765/${lang}/`);
    await mobile.evaluate(() => document.fonts.ready);
    await mobile.screenshot({ path: `${out}/mobile.${lang}.png` });
    if (await mobile.evaluate(() => document.documentElement.scrollWidth > innerWidth))
      throw new Error(`Mobile horizontal overflow: ${lang}`);
    const titleFits = await mobile.locator("h1.display").evaluate(title => {
      const range = document.createRange(); range.selectNodeContents(title);
      return range.getBoundingClientRect().right <= innerWidth;
    });
    if (!titleFits) throw new Error(`Mobile title clipping: ${lang}`);
    await mobile.close();
  }
  await page.goto("http://127.0.0.1:8765/en/");
  await page.selectOption("#film-language", "zh-CN");
  const sources = await page.locator(".film-card video").evaluateAll(nodes => nodes.map(n => n.currentSrc || n.src));
  if (!sources.every(src => src.includes(".zh-CN.mp4"))) throw new Error("Video language switch did not update all sources");
  await page.goto("http://127.0.0.1:8765/en/lab-01.html");
  await page.locator("[data-complete]").click();
  await page.reload();
  if (await page.locator("[data-complete]").getAttribute("aria-pressed") !== "true")
    throw new Error("Completion progress did not persist");
  await page.goto("http://127.0.0.1:8765/slides/moonshot.en.html");
  if (await page.locator(".slide").count() !== 31) throw new Error("Slide count is not 31");
  await page.keyboard.press("ArrowRight");
  await page.waitForTimeout(200);
  if (await page.evaluate(() => scrollY) < 100) throw new Error("Slide keyboard navigation failed");
  if (errors.length) throw new Error(`Browser errors: ${errors.join("; ")}`);
  console.log("Captured 21 real screenshots; desktop/mobile, localization, progress and slides passed.");
} finally {
  await browser?.close();
  server.kill("SIGTERM");
}
