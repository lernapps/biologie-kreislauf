import { expect, test } from "vite-plus/test";
import {
  about,
  check,
  describe,
  generate,
  mistakes,
  params,
  reason,
  show,
  solution,
  template,
  wrong,
  type Props,
} from "./TeilchenReise.ts";

const props: Props = {
  tasks: [
    { text: "Hier wird der Bissen zu Brei.", station: "magen" },
    { text: "Hier gehen die Bausteine ins Blut.", station: "duenndarm" },
    { text: "Hier wird dem Rest Wasser entzogen.", station: "dickdarm" },
  ],
  stations: [
    { id: "start", label: "Teller", size: 5, hereHappens: "Das Brot liegt ganz." },
    { id: "mund", label: "Mund", size: 4, hereHappens: "Zähne zerkleinern." },
    { id: "magen", label: "Magen", size: 3, hereHappens: "Brei." },
    { id: "duenndarm", label: "Dünndarm", size: 1, hereHappens: "Bausteine." },
    { id: "dickdarm", label: "Dickdarm", size: 1, hereHappens: "Wasser entzogen." },
  ],
  messages: { tooEarly: "{organ}: {here} Das ist zu früh.", tooLate: "{organ}: {here} Das ist zu spät." },
};

test("the tasks come in turn; the right organ passes, another fails", () => {
  for (let seed = 1; seed <= 50; seed++) {
    const task = generate(seed, props);
    expect(check(task, solution(task))).toBe(true);
    expect(check(task, wrong(task))).toBe(false);
    for (const answer of mistakes(task, props)) if (answer) expect(check(task, answer)).toBe(false);
    expect(params(task, props, "de")["Aufgabe"]).toBe(props.tasks[task.index]?.text);
  }
});

test("a wrong organ before the right one is too early, after it too late", () => {
  const task = generate(2, props);
  expect(reason(task, { station: "mund" }, props)).toBe("Mund: Zähne zerkleinern. Das ist zu früh.");
  expect(reason(task, { station: "dickdarm" }, props)).toBe("Dickdarm: Wasser entzogen. Das ist zu spät.");
  expect(reason(task, { station: "duenndarm" }, props)).toBeUndefined();
});

test("describe, show and template", () => {
  const task = generate(1, props);
  expect(describe(task, props, "de").solution).toContain("Magen");
  expect(show({ station: "magen" }, task, props)).toBe("Magen");
  expect(template(props, "de")).toContain("{Aufgabe}");
  expect(about.mistakes.length).toBe(2);
});
