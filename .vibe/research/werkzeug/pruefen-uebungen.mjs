// Eigenschaftsprüfung der Übungen aller Seiten (node .vibe/research/werkzeug/pruefen-uebungen.mjs).
// Meldet je Frage: Platz der richtigen Option, Länge der richtigen gegenüber den falschen, Wörter der Frage in der
// richtigen Option, "immer/nie" nur in falschen Optionen, fehlende info; und je Seite die Verteilung der Plätze.
import { readFileSync, readdirSync } from "node:fs";
import { parse } from "yaml";

const root = "src";
const stop = new Set(
  "der die das den dem des ein eine einen einem und oder aber nicht ist sind wird werden hat haben im in am an auf aus von zu zum zur mit für wie was wo wann warum welche welcher welches dass weil damit auch noch nur dann also es sich sie er ihr ihre ihren seine mehr als bei nach vor durch über unter".split(
    " ",
  ),
);
const words = (t) => (t.toLowerCase().match(/[a-zäöüß]{5,}/g) ?? []).filter((w) => !stop.has(w));
const problems = [];
const perPage = {};

function questions(blocks, out = []) {
  for (const b of blocks ?? []) {
    if (["single-choice", "multiple-choice", "true-false", "number", "ordering", "matching"].includes(b.type))
      out.push(b);
    if (b.blocks) questions(b.blocks, out);
  }
  return out;
}

for (const ch of readdirSync(root, { withFileTypes: true })) {
  if (!ch.isDirectory() || ["components", "data", "images", "models"].includes(ch.name)) continue;
  for (const f of readdirSync(`${root}/${ch.name}`)) {
    if (!f.endsWith(".yaml") || f === "chapter.yaml") continue;
    const page = parse(readFileSync(`${root}/${ch.name}/${f}`, "utf8"));
    const qs = questions(page.blocks);
    const pos = [];
    let deeper = 0;
    for (const q of qs) {
      const id = `${ch.name}/${f.replace(".yaml", "")}#${q.id}`;
      if (q.type === "single-choice" || q.type === "multiple-choice") {
        const opts = q.options;
        const right = opts.map((o, i) => (o.correct ? i : -1)).filter((i) => i >= 0);
        if (q.type === "single-choice" && right.length !== 1) problems.push(`${id}: ${right.length} richtige Optionen`);
        pos.push(right[0]);
        const wrong = opts.filter((o) => !o.correct);
        for (const o of opts) if (!o.info) problems.push(`${id}: Option ohne info: ${o.text}`);
        const lr = Math.max(...right.map((i) => opts[i].text.length));
        const lw = Math.max(...wrong.map((o) => o.text.length));
        const avgw = wrong.reduce((a, o) => a + o.text.length, 0) / wrong.length;
        if (lr > lw) problems.push(`${id}: richtige Option ist die längste (${lr} gegen ${lw})`);
        else if (lr > avgw * 1.4)
          problems.push(`${id}: richtige Option deutlich länger als der Schnitt (${lr} gegen ${Math.round(avgw)})`);
        const qw = new Set(words(q.text));
        for (const i of right) {
          const hit = words(opts[i].text).filter((w) => qw.has(w));
          if (hit.length) problems.push(`${id}: Wörter der Frage in der richtigen Option: ${hit.join(", ")}`);
        }
        const abs = /\b(immer|nie|niemals|nur|stets|jede[rsmn]?|alle)\b/i;
        const inRight = right.some((i) => abs.test(opts[i].text));
        const inWrong = wrong.some((o) => abs.test(o.text));
        if (inWrong && !inRight) problems.push(`${id}: "immer/nie/nur/alle" nur in falschen Optionen`);
        if (new Set(opts.map((o) => o.text)).size !== opts.length) problems.push(`${id}: doppelte Optionen`);
      }
      if (["single-choice", "multiple-choice", "true-false"].includes(q.type) || q.generated) deeper++;
      if (q.type === "true-false") pos.push(q.answer ? 0 : 1);
    }
    const hist = {};
    for (const p of pos) hist[p] = (hist[p] ?? 0) + 1;
    perPage[`${ch.name}/${f}`] = { fragen: qs.length, plaetzeRichtig: hist };
    const sc = pos.filter((p) => p === 0).length;
    if (pos.length >= 4 && sc / pos.length > 0.4)
      problems.push(`${ch.name}/${f}: richtige Option zu oft an Platz 1 (${sc} von ${pos.length})`);
  }
}
console.log(JSON.stringify(perPage, null, 1));
console.log(problems.length ? "FUNDE:\n" + problems.join("\n") : "keine Funde");
