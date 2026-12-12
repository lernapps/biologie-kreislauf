// The logic of PulsDiagramm.vue, the diagram of two invented pulse measurements before, during and after a short
// effort: pure functions that turn the measured points into the positions and paths of the drawing (viewBox 0 0 640 360).
// Own work, CC BY-SA 4.0, Oliver Jägle.

/** One measurement: the minute and the pulse of two invented children, in beats per minute. */
export interface Point {
  minute: number;
  pulseA: number;
  pulseB: number;
}

/** The frame of the diagram inside the viewBox. */
export const frame = { left: 64, right: 620, top: 24, bottom: 290 } as const;

/** The limits of the axes: minutes and beats per minute. */
export interface Axes {
  minuteMax: number;
  pulseMin: number;
  pulseMax: number;
}

/** The axes for a set of points: minutes from 0 to the last one, the pulse rounded outwards to steps of 20. */
export function axes(points: readonly Point[]): Axes {
  const values = points.flatMap((p) => [p.pulseA, p.pulseB]).filter(Number.isFinite);
  const minutes = points.map((p) => p.minute).filter(Number.isFinite);
  if (values.length === 0 || minutes.length === 0) return { minuteMax: 10, pulseMin: 60, pulseMax: 160 };
  return {
    minuteMax: Math.max(1, ...minutes),
    pulseMin: Math.floor(Math.min(...values) / 20) * 20,
    pulseMax: Math.ceil(Math.max(...values) / 20) * 20,
  };
}

const round = (value: number): number => Math.round(value * 10) / 10;

/** The x position of a minute. */
export function x(minute: number, a: Axes): number {
  return round(frame.left + ((frame.right - frame.left) * minute) / a.minuteMax);
}

/** The y position of a pulse: high pulses are up. */
export function y(pulse: number, a: Axes): number {
  return round(frame.bottom - ((frame.bottom - frame.top) * (pulse - a.pulseMin)) / (a.pulseMax - a.pulseMin));
}

/** The path of one series as a line through its points. */
export function path(points: readonly Point[], series: "pulseA" | "pulseB", a: Axes): string {
  return points.map((p, i) => `${i === 0 ? "M" : "L"}${x(p.minute, a)} ${y(p[series], a)}`).join(" ");
}

/** The ticks of the pulse axis: every 20 beats from the minimum to the maximum. */
export function pulseTicks(a: Axes): number[] {
  const ticks: number[] = [];
  for (let value = a.pulseMin; value <= a.pulseMax; value += 20) ticks.push(value);
  return ticks;
}

/** The ticks of the minute axis: every two minutes. */
export function minuteTicks(a: Axes): number[] {
  const ticks: number[] = [];
  for (let value = 0; value <= a.minuteMax; value += 2) ticks.push(value);
  return ticks;
}

/** A phase of the experiment as a band of the diagram: from a minute to a minute. */
export interface Phase {
  id: string;
  label: string;
  from: number;
  to: number;
}

/** The band of a phase: its left edge and width, within the frame. */
export function band(phase: Phase, a: Axes): { x: number; width: number } {
  const left = x(Math.max(0, phase.from), a);
  const right = x(Math.min(a.minuteMax, phase.to), a);
  return { x: left, width: Math.max(0, round(right - left)) };
}
