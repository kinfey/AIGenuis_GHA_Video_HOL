import { chromium } from "playwright";
import { spawn } from "node:child_process";
import { writeFile } from "node:fs/promises";

const base = "http://127.0.0.1:8766";
const server = spawn("python3", ["tools/serve.py", "--port", "8766"], { stdio: "ignore" });
const languages = ["en", "zh-CN", "zh-TW"];
const widths = [320, 375, 390, 430];
const errors = [];
const results = [];
const downloads = [];
let browser;
try {
  for (let attempt = 0; attempt < 30; attempt++) {
    const ready = await fetch(`${base}/en/`).then(r => r.ok, () => false);
    if (ready) break;
    if (attempt === 29) throw new Error("Preview server did not become ready");
    await new Promise(resolve => setTimeout(resolve, 200));
  }
  browser = await chromium.launch({ channel: "chrome", headless: true });
  const root = await browser.newPage();
  await root.goto(base);
  await root.waitForURL("**/en/");
  if (await root.locator("html").getAttribute("lang") !== "en")
    throw new Error("Root page is not English");
  await root.close();
  for (const lang of languages) {
    for (const width of widths) {
      const page = await browser.newPage({ viewport: { width, height: 844 }, isMobile: true, hasTouch: true });
      page.on("pageerror", error => errors.push(error.message));
      const paths = [`/${lang}/`, ...Array.from({ length: 5 }, (_, n) => `/${lang}/lab-0${n + 1}.html`),
        ...Array.from({ length: 5 }, (_, n) => `/${lang}/studio-0${n + 1}.html`), `/slides/moonshot.${lang}.html`];
      for (const path of paths) {
        await page.goto(base + path);
        await page.evaluate(() => document.fonts.ready);
        if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth))
          throw new Error(`Horizontal overflow at ${width}px: ${path}`);
        if (path === `/${lang}/`) {
          const titleFits = await page.locator("h1.display").evaluate(title => {
            const range = document.createRange();
            range.selectNodeContents(title);
            const bounds = range.getBoundingClientRect();
            return bounds.left >= 0 && bounds.right <= innerWidth;
          });
          if (!titleFits) throw new Error(`Hero title clipped at ${width}px: ${lang}`);
          const targets = await page.locator(".language a").evaluateAll(nodes =>
            nodes.every(node => node.getBoundingClientRect().height >= 44));
          if (!targets) throw new Error("Language switch does not have 44px touch targets");
          if (width === 390) {
            await page.screenshot({ path: `docs/assets/screenshots/mobile.${lang}.png` });
            if (await page.locator(".pptx-link").count() !== 3)
              throw new Error(`Expected three public PowerPoint links: ${lang}`);
            const pending = page.waitForEvent("download");
            await page.locator(`.pptx-link[href$="moonshot.${lang}.pptx"]`).click();
            const download = await pending;
            if (download.suggestedFilename() !== `moonshot.${lang}.pptx` || await download.failure())
              throw new Error(`PowerPoint download failed: ${lang}`);
            downloads.push({ language: lang, filename: download.suggestedFilename(), passed: true });
          }
        }
        if (path.includes("/slides/") && await page.locator(".slide").count() !== 31)
          throw new Error(`Expected 31 browser slides: ${lang}`);
        results.push({ language: lang, width, page: path, horizontalOverflow: false });
      }
      await page.close();
    }
  }
  if (errors.length) throw new Error(errors.join("; "));
  await writeFile("docs/evidence/mobile.json", JSON.stringify({
    defaultLanguage: "en", rootRedirectVerified: true, widths,
    pagesChecked: results.length, device: "Chrome touch viewport emulation, not a physical-device claim",
    publicPowerPointDownloads: downloads,
    checks: results, passed: true,
  }, null, 2) + "\n");
  console.log(`English root and ${results.length} mobile page/viewport checks passed.`);
} finally {
  await browser?.close();
  server.kill("SIGTERM");
}
