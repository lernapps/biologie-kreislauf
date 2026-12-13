// Setzt src/images/koerper-gesamt.svg in src/components/KoerperumrissZeichnung.ts um (Baum der SVG-Elemente).
// Aufruf: node .vibe/research/werkzeug/zeichnung.mjs   (danach formatiert das Skript die Datei mit vp fmt)
import { readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const svg = readFileSync(resolve(root, "src/images/koerper-gesamt.svg"), "utf8");
const out = resolve(root, "src/components/KoerperumrissZeichnung.ts");

/** Liest die Elemente (ohne Text) als Baum {t, a, c}. Die SVGs sind einfach: keine Kommentare, kein CDATA. */
function parse(text) {
  const top = { t: "#root", a: {}, c: [] };
  const stack = [top];
  for (const m of text.matchAll(/<(\/?)([a-zA-Z]+)((?:\s+[a-zA-Z:-]+="[^"]*")*)\s*(\/?)>/g)) {
    const [, close, tag, attrText, selfClose] = m;
    if (close) {
      stack.pop();
      continue;
    }
    const a = {};
    for (const am of attrText.matchAll(/([a-zA-Z:-]+)="([^"]*)"/g)) a[am[1]] = am[2];
    const node = { t: tag, a };
    const parent = stack[stack.length - 1];
    (parent.c ??= []).push(node);
    if (!selfClose) stack.push(node);
  }
  return top.c[0];
}

const svgNode = parse(svg);
const parts = (svgNode.c ?? []).filter((n) => n.t !== "title" && n.t !== "desc");
for (const forbidden of ["text", "script", "image", "use", "a"])
  if (JSON.stringify(parts).includes(`"t":"${forbidden}"`)) throw new Error(`Element <${forbidden}> ist nicht erlaubt`);

const layers = parts
  .filter((n) => n.t === "g" && n.a.id?.startsWith("ebene-") && n.c?.length)
  .map((n) => n.a.id.slice("ebene-".length));

const ts = `// The drawing of the body outline with its layers, generated from the own drawing koerper-gesamt.svg (src/images/):
// the tree of its SVG elements, which Koerperumriss.vue renders. Own work, CC BY-SA 4.0, Oliver Jägle.
// A component may not load files, so the paths are in the bundle.

/** One SVG element of the drawing: its tag, its attributes and its children. */
export interface Part {
  t: string;
  a: Record<string, string>;
  c?: Part[];
}

/** The ids of the layers of the body that the drawing has. */
export type LayerId = ${layers.map((l) => JSON.stringify(l)).join(" | ")};

/** The elements of the drawing: first defs, then the layers as groups with the id ebene-<layer>. */
export const parts: Part[] = ${JSON.stringify(parts)};
`;
writeFileSync(out, ts);
execFileSync(resolve(root, "node_modules/.bin/vp"), ["fmt", out], { cwd: root, stdio: "inherit" });
console.log(`${out}: ${layers.join(", ")}`);
