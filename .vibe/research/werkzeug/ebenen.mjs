// Erzeugt die Ebenen Atmung und Kreislauf des Körperumrisses (eigene Zeichnung, CC BY-SA 4.0, Oliver Jägle):
// koerper-atmung.svg, koerper-kreislauf.svg, die beiden *-mit-umriss.svg und die Gruppen in koerper-gesamt.svg.
// Aufruf: node .vibe/research/werkzeug/ebenen.mjs   (danach zeichnung.mjs für KoerperumrissZeichnung.ts)
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const bilder = resolve(dirname(fileURLToPath(import.meta.url)), "../../../src/images");
const AT = { linie: "#1f5f8b", flaeche: "#bfe0f2" };
const KR = { linie: "#6b1a6b", flaeche: "#e3b5e3" };

// ---------- Atmung ----------
/** Muster der Lunge: Bläschen (offene Kreise) auf heller Fläche. */
const atMuster = (p) =>
  `<pattern id="${p}blaeschen" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="${AT.flaeche}"/><circle cx="2.5" cy="2.5" r="1.7" fill="none" stroke="${AT.linie}" stroke-width="0.8"/><circle cx="7" cy="7" r="1.7" fill="none" stroke="${AT.linie}" stroke-width="0.8"/></pattern>`;

function atmung(p) {
  const lunge = (d) =>
    `<path d="${d}" fill="url(#${p}blaeschen) ${AT.flaeche}" stroke="${AT.linie}" stroke-width="2.2" stroke-linejoin="round"/>`;
  const rohr = (d, w) =>
    `<path d="${d}" fill="none" stroke="${AT.linie}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="${d}" fill="none" stroke="${AT.flaeche}" stroke-width="${w - 3.4}" stroke-linecap="round" stroke-linejoin="round"/>`;
  return (
    // Lungenflügel: links im Bild der größere (rechter Lungenflügel), rechts im Bild der kleinere mit Herzbucht
    lunge(
      "M186 207C178 203 168 209 162 221C155 235 150 255 150 272C150 281 155 285 163 282C172 278 184 277 192 280C194 266 194 240 193 222C193 214 191 209 186 207Z",
    ) +
    lunge(
      "M214 208C222 204 232 210 238 222C245 236 249 256 249 272C249 281 245 285 238 283C234 281 231 280 229 280C229 266 222 253 208 247C207 238 207 228 207 222C207 214 209 210 214 208Z",
    ) +
    // Luftröhre mit Knorpelspangen, zwei Hauptbronchien
    rohr("M200 156V215", 11) +
    rohr("M200 215L185 233M200 215L215 233", 8) +
    `<path d="M200 160V212" fill="none" stroke="${AT.linie}" stroke-width="7.6" stroke-dasharray="1.4 5.6"/>` +
    // Verästelung der Bronchien
    `<path d="M185 233L172 226M185 233L165 246M185 233L176 262M172 226L165 220M172 226L163 232M165 246L157 244M165 246L160 258M176 262L167 270M176 262L183 272` +
    `M215 233L228 226M215 233L235 246M215 233L222 244M228 226L235 220M228 226L237 232M235 246L243 244M235 246L240 260" fill="none" stroke="${AT.linie}" stroke-width="2.2" stroke-linecap="round"/>` +
    // Zwerchfell: Kuppel-Linie unter den Lungen
    `<path d="M147 303C152 288 180 281 200 290C220 281 248 288 253 303" fill="none" stroke="${AT.linie}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="M147 303C152 288 180 281 200 290C220 281 248 288 253 303" fill="none" stroke="${AT.flaeche}" stroke-width="1" stroke-dasharray="4 4"/>`
  );
}

// ---------- Kreislauf ----------
/** Muster des Herzens: schräges Gitter auf heller Fläche. */
const krMuster = (p) =>
  `<pattern id="${p}gitter" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="${KR.flaeche}"/><path d="M0 3H6M3 0V6" stroke="${KR.linie}" stroke-width="0.8"/></pattern>`;

function kreislauf(p) {
  const huelle = (d, w) =>
    `<path d="${d}" fill="none" stroke="${KR.flaeche}" stroke-width="${w + 3}" stroke-linecap="round" stroke-linejoin="round"/>`;
  /** Arterie: durchgezogene Linie auf heller Hülle. */
  const arterie = (d, w) =>
    huelle(d, w) +
    `<path d="${d}" fill="none" stroke="${KR.linie}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
  /** Vene: gestrichelte Linie auf heller Hülle. */
  const vene = (d, w) =>
    huelle(d, w) +
    `<path d="${d}" fill="none" stroke="${KR.linie}" stroke-width="${w}" stroke-dasharray="${(w * 1.2).toFixed(1)} ${(w * 0.9).toFixed(1)}" stroke-linejoin="round"/>`;
  return (
    // Venen (gestrichelt): Arme zur oberen Hohlvene, Beine zur unteren Hohlvene
    vene(
      "M48 470L82 354L123 230Q128 215 143 211C160 206 184 210 195 224M352 470L318 354L277 230Q272 214 256 209C236 203 208 208 195 224",
      3,
    ) +
    vene("M160 825L159 640L161 480C164 455 190 445 195 425M240 825L241 640L239 480C236 452 200 447 195 425", 3) +
    vene("M195 222V425", 5) +
    // Arterien (durchgezogen): Kopf, Arme, Bauchschlagader, Beine
    arterie("M189 213V150M212 221V150", 3) +
    arterie(
      "M55 472L89 357L130 236Q135 221 149 217C166 212 192 213 207 225M345 472L311 357L270 236Q265 221 251 217C238 213 226 216 217 224",
      3,
    ) +
    arterie("M167 825L166 640L168 480C171 458 200 446 205 425M233 825L234 640L232 480C230 458 210 446 205 425", 3) +
    // Aorta mit Bogen, läuft hinter dem Herzen nach unten
    arterie("M206 242C204 220 225 217 225 238C225 262 205 272 205 292V425", 5) +
    // Lungenarterie (durchgezogen) und Lungenvenen (gestrichelt) als kurze Stümpfe
    arterie("M200 243C199 234 196 232 184 233", 5) +
    vene("M190 257L174 255M231 255L246 252", 4.5) +
    // Herz, Spitze nach unten rechts im Bild (linke Körperseite)
    `<path d="M194 242C199 235 212 234 220 240C229 246 234 258 232 268C231 277 228 283 224 285C214 284 198 278 191 267C187 259 188 249 194 242Z" fill="url(#${p}gitter) ${KR.flaeche}" stroke="${KR.linie}" stroke-width="2.4" stroke-linejoin="round"/>` +
    `<path d="M207 238C208 252 214 270 223 283" fill="none" stroke="${KR.linie}" stroke-width="1.8" stroke-linecap="round"/>`
  );
}

// ---------- Dateien ----------
const umriss = readFileSync(resolve(bilder, "koerper-umriss.svg"), "utf8").match(/<g id="ebene-umriss">.*<\/g>/)[0];
const datei = (p, titel, beschr, defs, gruppen) =>
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 900" role="img" aria-labelledby="${p}titel ${p}beschr">\n` +
  `<title id="${p}titel">${titel}</title>\n<desc id="${p}beschr">${beschr}</desc>\n<defs>${defs}</defs>\n${gruppen.join("\n")}\n</svg>\n`;
const g = (id, inhalt) => `<g id="ebene-${id}">${inhalt}</g>`;

const atBeschr =
  "Die Luftröhre führt vom Hals nach unten und teilt sich in zwei Hauptbronchien, die sich in den beiden Lungenflügeln verästeln. Der Lungenflügel rechts im Bild ist etwas kleiner und hat eine Einbuchtung für das Herz. Unter den Lungen liegt das Zwerchfell als Kuppel.";
const krBeschr =
  "Das Herz liegt in der Mitte der Brust, seine Spitze zeigt nach unten rechts im Bild. Vom Herzen führen Arterien als durchgezogene Linien in Kopf, Arme, Rumpf und Beine; Venen als gestrichelte Linien führen zurück zum Herzen. Am Herzen sitzen der Bogen der Aorta, die Hohlvene und kurze Stümpfe der Lungenarterie und der Lungenvenen.";

writeFileSync(
  resolve(bilder, "koerper-atmung.svg"),
  datei("at-", "Atmungsorgane des Menschen", atBeschr, atMuster("at-"), [g("atmung", atmung("at-"))]),
);
writeFileSync(
  resolve(bilder, "koerper-atmung-mit-umriss.svg"),
  datei(
    "atu-",
    "Atmungsorgane des Menschen im Körperumriss",
    `Körperumriss von vorn. Darin: ${atBeschr}`,
    atMuster("atu-"),
    [umriss, g("atmung", atmung("atu-"))],
  ),
);
writeFileSync(
  resolve(bilder, "koerper-kreislauf.svg"),
  datei("kr-", "Herz und Blutgefäße des Menschen", krBeschr, krMuster("kr-"), [g("kreislauf", kreislauf("kr-"))]),
);
writeFileSync(
  resolve(bilder, "koerper-kreislauf-mit-umriss.svg"),
  datei(
    "kru-",
    "Herz und Blutgefäße des Menschen im Körperumriss",
    `Körperumriss von vorn. Darin: ${krBeschr}`,
    krMuster("kru-"),
    [umriss, g("kreislauf", kreislauf("kru-"))],
  ),
);

// koerper-gesamt.svg: Muster ergänzen, die beiden Gruppen füllen, Titel und Beschreibung anpassen. Mehrfach ausführbar.
const gesamtPfad = resolve(bilder, "koerper-gesamt.svg");
let gesamt = readFileSync(gesamtPfad, "utf8");
gesamt = gesamt
  .replace(/<pattern id="ge-(at|kr)-[^"]*".*?<\/pattern>/g, "")
  .replace("</defs>", `${atMuster("ge-at-")}${krMuster("ge-kr-")}</defs>`)
  .replace(/<g id="ebene-atmung"(\/>|>.*<\/g>)\n/, `${g("atmung", atmung("ge-at-"))}\n`)
  .replace(/<g id="ebene-kreislauf"(\/>|>.*<\/g>)\n/, `${g("kreislauf", kreislauf("ge-kr-"))}\n`)
  .replace(
    /<title id="ge-titel">.*<\/title>/,
    `<title id="ge-titel">Körper des Menschen mit Skelett, Muskeln, Verdauungsorganen, Atmungsorganen und Kreislauf</title>`,
  )
  .replace(
    /<desc id="ge-beschr">.*<\/desc>/,
    `<desc id="ge-beschr">Körperumriss von vorn mit fünf übereinander liegenden Ebenen: Skelett, Muskeln, Verdauungsorgane, Atmungsorgane (Luftröhre, Lunge, Zwerchfell) und Kreislauf (Herz und Blutgefäße). Die Ebenen lassen sich einzeln ein- und ausblenden.</desc>`,
  );
writeFileSync(gesamtPfad, gesamt);

// ---------- Kontrast (WCAG) ----------
const lum = (hex) => {
  const [r, gr, b] = [1, 3, 5]
    .map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * gr + 0.0722 * b;
};
const k = (a, b) => ((Math.max(lum(a), lum(b)) + 0.05) / (Math.min(lum(a), lum(b)) + 0.05)).toFixed(1);
for (const [name, f] of [
  ["Atmung", AT],
  ["Kreislauf", KR],
])
  console.log(
    `${name}: Linie/Körperfläche ${k(f.linie, "#eef1f7")}  Linie/Füllung ${k(f.linie, f.flaeche)}  Linie/Weiß ${k(f.linie, "#ffffff")}  Füllung/dunkel #1c1c24 ${k(f.flaeche, "#1c1c24")}`,
  );
console.log(`Atmung-Linie/Kreislauf-Linie ${k(AT.linie, KR.linie)}, Füllungen ${k(AT.flaeche, KR.flaeche)}`);
