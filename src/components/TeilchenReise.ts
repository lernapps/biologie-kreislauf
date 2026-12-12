// The logic of TeilchenReise.vue, the journey of the nutrient particle from Jona's sandwich through the digestive organs:
// pure functions, which the build tests over fixed seeds. A task describes what happens in one organ; the learner sends
// the particle to that organ with "Weiter" and "Zurück". The organs and what happens in each are records of the data
// file src/data/organe.yaml.

/** An organ of the journey. */
export interface Station {
  id: string;
  label: string;
  /** How big the particle is there, 5 the whole bread, 1 the smallest building block. */
  size: number;
  /** What happens in this organ, in one sentence. */
  hereHappens: string;
}

/** The props the logic needs. */
export interface Props {
  tasks: readonly { text: string; station: string }[];
  stations: readonly Station[];
  messages?: {
    /** The particle is not as far as the organ of the question; {here} is what happens where the learner sent it. */
    tooEarly: string;
    /** The particle has already gone past; {here} is what happens where the learner sent it. */
    tooLate: string;
  };
}

/** The task: which question and which organ it asks for. */
export interface Task {
  index: number;
  station: string;
}

/** The organ the learner sent the particle to. */
export interface Answer {
  station: string;
}

/** The task of `seed`: the tasks of the props in turn. */
export function generate(seed: number, props?: Props): Task {
  const count = props?.tasks.length ?? 1;
  const index = (Math.max(1, seed) - 1) % count;
  return { index, station: props?.tasks[index]?.station ?? "magen" };
}

/** Whether the particle is in the organ the question asks for. */
export function check(task: Task, answer: Answer): boolean {
  return answer.station === task.station;
}

/** The right answer. */
export function solution(task: Task): Answer {
  return { station: task.station };
}

/** A wrong answer: another organ. */
export function wrong(task: Task): Answer {
  return { station: task.station === "start" ? "mund" : "start" };
}

/** The app's message for a wrong organ: where the particle is, and what happens there. */
export function reason(task: Task, answer: Answer, props: Props, _lang?: string): string | undefined {
  const messages = props.messages;
  if (!messages || check(task, answer)) return undefined;
  const order = props.stations.map((s) => s.id);
  const here = props.stations.find((s) => s.id === answer.station);
  const text = order.indexOf(answer.station) < order.indexOf(task.station) ? messages.tooEarly : messages.tooLate;
  return text.replace("{organ}", here?.label ?? answer.station).replace("{here}", here?.hereHappens ?? "");
}

/** An answer as text. */
export function show(answer: Answer, _task?: Task, props?: Props, _lang?: string): string {
  return props?.stations.find((s) => s.id === answer.station)?.label ?? answer.station;
}

/** The task as a learner sees it, and its solution. */
export function describe(task: Task, props: Props, _lang: string): { task: string; solution: string } {
  const organ = props.stations.find((s) => s.id === task.station);
  return {
    task: `${props.tasks[task.index]?.text ?? ""} Du schickst das Teilchen mit „Weiter“ und „Zurück“ zu diesem Organ.`,
    solution: `${organ?.label ?? task.station}: ${organ?.hereHappens ?? ""}`,
  };
}

/** The task once, with {Aufgabe} for the sentence that changes. */
export function template(_props: Props, _lang: string): string {
  return "Schicke das Teilchen zu dem Organ. {Aufgabe}";
}

/** What sets a task: its sentence. */
export function params(task: Task, props: Props, _lang: string): Record<string, string> {
  return { Aufgabe: props.tasks[task.index]?.text ?? "" };
}

/** The answers of the typical mistakes of about.mistakes: too early (the start), too late (the large intestine). */
export function mistakes(task: Task, _props?: Props): (Answer | undefined)[] {
  return [
    task.station === "start" ? undefined : { station: "start" },
    task.station === "dickdarm" ? undefined : { station: "dickdarm" },
  ];
}

/** What the exercise is, for a tutor. */
export const about = {
  task: "Eine Reise des Nährstoff-Teilchens aus Jonas Pausenbrot durch die Verdauungsorgane: Pausenbrot, Mund, Speiseröhre, Magen, Dünndarm, Dickdarm. Die Aufgabe beschreibt, was in einem Organ geschieht. Das Kind schickt das Teilchen mit „Weiter“ und „Zurück“ zu diesem Organ. Die Größe des Teilchens zeigt, wie weit das Brot schon zerlegt ist.",
  answer: "Das Organ, bei dem das Teilchen steht.",
  correct: "Richtig, wenn das Teilchen im Organ steht, in dem das Beschriebene geschieht.",
  mistakes: [
    "Das Teilchen steht zu früh auf dem Weg, zum Beispiel noch auf dem Teller.",
    "Das Teilchen ist schon zu weit, zum Beispiel im Dickdarm.",
  ],
};
