// Vorschau: rendert jede Ebene einzeln auf dem Umriss und alle zusammen, 360 und 1280 px breit, weiß und dunkel.
// Aufruf: node .vibe/research/werkzeug/preview.cjs   (schreibt PNGs nach .vibe/research/preview/)
// Passt der Browser nicht zum Playwright des Projekts: PLAYWRIGHT_MODUL=/pfad/zu/playwright node preview.cjs
const { chromium } = require(process.env.PLAYWRIGHT_MODUL || "playwright");
const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(__dirname, "../../..");
const bilder = path.join(root, "src/images");
const ziel = path.join(root, ".vibe/research/preview");
const ebenen = ["skelett", "muskeln", "verdauung", "atmung", "kreislauf"];

(async () => {
  fs.mkdirSync(ziel, { recursive: true });
  const gesamt = fs.readFileSync(path.join(bilder, "koerper-gesamt.svg"), "utf8");
  const browser = await chromium.launch();
  const bild = async (name, svg, breite, dunkel, clip) => {
    const page = await browser.newPage({ viewport: { width: breite, height: 900 } });
    await page.setContent(
      `<body style="margin:0;background:${dunkel ? "#1c1c24" : "#fff"}"><div id="b" style="width:${clip ? breite + "px" : "min(100vw,16rem)"};margin:0 auto">${svg}</div>` +
        (clip ? `<style>svg{display:block}</style>` : ""),
    );
    if (clip) await page.locator("svg").evaluate((el, vb) => el.setAttribute("viewBox", vb), clip);
    await page.screenshot({
      path: path.join(ziel, `${name}-${breite}-${dunkel ? "dunkel" : "weiss"}.png`),
      fullPage: true,
    });
    await page.close();
  };
  const nur = (an) =>
    gesamt.replace(/<g id="ebene-([a-z]+)"/g, (m, e) => (e === "umriss" || an.includes(e) ? m : `${m} display="none"`));
  const varianten = [
    ...["atmung", "kreislauf"].map((e) => [
      e,
      fs.readFileSync(path.join(bilder, `koerper-${e}-mit-umriss.svg`), "utf8"),
    ]),
    ...["atmung", "kreislauf"].map((e) => [`nur-${e}`, fs.readFileSync(path.join(bilder, `koerper-${e}.svg`), "utf8")]),
    ...ebenen.map((e) => [`gesamt-${e}`, nur([e])]),
    ["gesamt-atmung-kreislauf", nur(["atmung", "kreislauf"])],
    ["gesamt-alle", nur(ebenen)],
  ];
  for (const [name, svg] of varianten)
    for (const breite of [360, 1280]) for (const dunkel of [false, true]) await bild(name, svg, breite, dunkel);
  // Ausschnitte (Brustraum und ganze Figur groß) zum genauen Hinsehen
  for (const [name, svg] of varianten.filter(([n]) => /atmung|kreislauf|alle/.test(n))) {
    await bild(`zoom-brust-${name}`, svg, 1280, false, "110 130 180 200");
    await bild(`zoom-brust-${name}`, svg, 1280, true, "110 130 180 200");
  }
  await bild("zoom-figur-gesamt-atmung-kreislauf", nur(["atmung", "kreislauf"]), 1280, false, "0 0 400 900");
  await browser.close();
})();
