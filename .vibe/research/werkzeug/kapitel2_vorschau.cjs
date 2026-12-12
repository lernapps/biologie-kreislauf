// Prüfung und Vorschau der Kapitel-2-Bilder (erzeugt von kapitel2_bilder.py).
// Aufruf: PLAYWRIGHT_MODULE=/opt/node22/lib/node_modules/playwright node .vibe/research/werkzeug/kapitel2_vorschau.cjs
// Schreibt je Bild <name>-360.png und <name>-1280.png nach .vibe/research/preview/ und gibt Regelprüfung,
// Kontrastwerte und die Mittelpunkte der Marker-Gruppen (in % der viewBox) aus.
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || process.env.PLAYWRIGHT_MODUL || "playwright");
const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(__dirname, "../../..");
const bilder = path.join(root, "src/images");
const ziel = path.join(root, ".vibe/research/preview");
const dateien = {
  "blut-bestandteile": ["plasma", "rote-blutkoerperchen", "weisse-blutkoerperchen", "blutplaettchen"],
  blutgefaesse: [
    "arterie",
    "vene",
    "kapillare",
    "venenklappe",
    "blutkoerperchen",
    "arterie-quer",
    "arterie-laengs",
    "vene-quer",
    "vene-laengs",
    "kapillare-quer",
    "kapillare-laengs",
  ],
  doppelkreislauf: [
    "herz",
    "rechter-vorhof",
    "rechte-kammer",
    "linker-vorhof",
    "linke-kammer",
    "aorta",
    "hohlvene",
    "lungenarterie",
    "lungenvene",
    "lunge",
    "koerper",
  ],
  "klasse-6b-blut": [],
  pulstasten: ["handgelenk", "finger", "pulsstelle"],
  "klasse-6b-puls": [],
};

const lum = (hex) => {
  const c = [1, 3, 5]
    .map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
};
const kontrast = (a, b) => {
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
};
// Linie gegen Fläche (Paare, wie sie in den Bildern vorkommen)
const paare = [
  ["rotes Blutkörperchen", "#5a0c08", "#e2503f"],
  ["rotes Blutkörperchen/Plasma", "#5a0c08", "#fbf0c0"],
  ["weißes Blutkörperchen", "#4f3f73", "#e6def0"],
  ["Zellkern", "#4f3f73", "#8f7bb8"],
  ["Blutplättchen", "#7a3d00", "#f39a2e"],
  ["Gefäßwand", "#6e1f2c", "#f1c3b6"],
  ["Wandkern", "#6e1f2c", "#b5646a"],
  ["Muskelschicht", "#6e1f2c", "#dc8a90"],
  ["Blut neutral", "#6e1f2c", "#e9a3a0"],
  ["Pfeil auf Blut", "#3d1027", "#e9a3a0"],
  ["sauerstoffreich/Grund", "#e0392b", "#f7f4ec"],
  ["sauerstoffarm/Grund", "#8c2f5a", "#f7f4ec"],
  ["sauerstoffreich/Lunge", "#e0392b", "#dceefa"],
  ["sauerstoffreich/Körper", "#e0392b", "#eef1f7"],
  ["Herzlinie/rechts", "#6b1a6b", "#ecd3e2"],
  ["Herzlinie/links", "#6b1a6b", "#fbd9d3"],
  ["Haut", "#5e3a1c", "#d9a67a"],
  ["Pulsstelle", "#8f1d1d", "#ef9484"],
  ["Klopfen auf Haut", "#8f1d1d", "#d9a67a"],
  ["Plasma-Wellen", "#9a7d14", "#fbf0c0"],
];

(async () => {
  fs.mkdirSync(ziel, { recursive: true });
  for (const [n, a, b] of paare) {
    const k = kontrast(a, b);
    console.log(`${k < 3 ? "!! " : "   "}Kontrast ${n}: ${k.toFixed(1)}`);
  }
  const browser = await chromium.launch();
  for (const [name, ids] of Object.entries(dateien)) {
    const datei = path.join(bilder, `${name}.svg`);
    const svg = fs.readFileSync(datei, "utf8");
    const fehler = [];
    if (/<text|<tspan|<script|<image|<foreignObject|<style/i.test(svg)) fehler.push("verbotenes Element");
    if (/href="(?!#)/.test(svg) || /url\((?!#)/.test(svg)) fehler.push("externer Verweis");
    if (!/role="img"/.test(svg) || !/<title>.+<\/title>/.test(svg) || !/<desc>.+<\/desc>/.test(svg))
      fehler.push("title/desc/role fehlt");
    if (fs.statSync(datei).size >= 50000) fehler.push("zu groß");
    const alleIds = [...svg.matchAll(/ id="([^"]+)"/g)].map((m) => m[1]);
    const doppelt = alleIds.filter((v, i) => alleIds.indexOf(v) !== i);
    if (doppelt.length) fehler.push("doppelte ids: " + doppelt.join(","));
    for (const id of ids) if (!alleIds.includes(id)) fehler.push("id fehlt: " + id);
    console.log(
      `\n${name}.svg  ${fs.statSync(datei).size} Bytes  ${fehler.length ? "FEHLER: " + fehler.join("; ") : "Regeln ok"}`,
    );
    for (const breite of [360, 1280]) {
      const page = await browser.newPage({ viewport: { width: breite, height: 800 } });
      const meldungen = [];
      page.on("console", (m) => meldungen.push(m.text()));
      page.on("pageerror", (e) => meldungen.push(String(e)));
      await page.setContent(
        `<body style="margin:0;background:#fff"><div style="width:${breite}px">${svg}</div><style>svg{display:block}</style>`,
      );
      if (breite === 1280 && ids.length) {
        const mitten = await page.evaluate((ids) => {
          const s = document.querySelector("svg");
          const vb = s.viewBox.baseVal;
          const r = s.getBoundingClientRect();
          return ids.map((id) => {
            const b = s.querySelector("#" + id).getBoundingClientRect();
            const p = (v, o, g) => (((v - o) / g) * 100).toFixed(1);
            return `${id}: Mitte ${p(b.x + b.width / 2, r.x, r.width)} % / ${p(b.y + b.height / 2, r.y, r.height)} %  (Kasten x ${(((b.x - r.x) / r.width) * vb.width).toFixed(0)}-${(((b.right - r.x) / r.width) * vb.width).toFixed(0)}, y ${(((b.y - r.y) / r.height) * vb.height).toFixed(0)}-${(((b.bottom - r.y) / r.height) * vb.height).toFixed(0)})`;
          });
        }, ids);
        console.log("   " + mitten.join("\n   "));
      }
      await page.locator("svg").screenshot({ path: path.join(ziel, `${name}-${breite}.png`) });
      if (meldungen.length) console.log("   Meldungen:", meldungen.join(" | "));
      await page.close();
    }
  }
  await browser.close();
})();
