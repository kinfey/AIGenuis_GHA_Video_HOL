import { chromium } from "playwright";
import { spawn } from "node:child_process";

const server = spawn("python3", ["-m", "http.server", "8766", "--bind", "127.0.0.1",
  "--directory", "work/compositions"], { stdio: "ignore" });
let browser;
try {
  browser = await chromium.launch({ channel: "chrome", headless: true });
  const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  for (const lang of ["zh-CN", "zh-TW", "en"]) {
    await page.goto(`http://127.0.0.1:8766/science.${lang}/index.html`);
    await page.evaluate(() => document.fonts.ready);
    const result = await page.evaluate(() => {
      window.renderAt(7.5);
      const first = document.querySelector("canvas").toDataURL();
      window.renderAt(23);
      const other = document.querySelector("canvas").toDataURL();
      window.renderAt(7.5);
      const again = document.querySelector("canvas").toDataURL();
      const captions = [];
      for (let shot = 0; shot < 6; shot++) {
        window.renderAt(shot * 5 + 2);
        const box = document.querySelector(".captions").getBoundingClientRect();
        captions.push({ bottom: box.bottom, left: box.left, right: box.right,
          title: document.querySelector("#title").textContent });
      }
      return { deterministic: first === again, animated: first !== other, captions };
    });
    if (!result.deterministic || !result.animated)
      throw new Error(`Animation is not deterministic or not moving: ${lang}`);
    if (result.captions.some(box => box.bottom > 864 || box.left < 54 || box.right > 486))
      throw new Error(`Science captions exceed the required safe area: ${lang}`);
  }
  if (errors.length) throw new Error(errors.join("; "));
  console.log("Three-language science scenes: repeatable seek, real motion and caption safe area passed.");
} finally {
  await browser?.close();
  server.kill("SIGTERM");
}
