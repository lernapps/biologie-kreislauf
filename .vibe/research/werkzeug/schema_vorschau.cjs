// Vorschau einzelner Schema-Bilder: 360 und 1280 px breit nach .vibe/research/preview/<name>-<breite>.png
// Aufruf: PLAYWRIGHT_MODULE=/pfad/zu/playwright node .vibe/research/werkzeug/schema_vorschau.cjs name1 name2 ...
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright");
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "../../..");
(async () => {
  const browser = await chromium.launch();
  for (const name of process.argv.slice(2)) {
    const svg = fs.readFileSync(path.join(root, "src/images", name + ".svg"), "utf8");
    for (const breite of [360, 1280]) {
      const page = await browser.newPage({ viewport: { width: breite, height: 400 } });
      await page.setContent(
        `<body style="margin:0;background:#fff"><style>svg{display:block;width:100%}</style>${svg}`,
      );
      await page.screenshot({
        path: path.join(root, ".vibe/research/preview", `${name}-${breite}.png`),
        fullPage: true,
      });
      await page.close();
    }
  }
  await browser.close();
})();
