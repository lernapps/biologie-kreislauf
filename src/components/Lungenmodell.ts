// The logic of Lungenmodell.vue, the working model of breathing (a bottle with a balloon and a rubber skin): pure
// functions. The position says how far the rubber skin (the diaphragm) is pulled down: 0 not at all, 1 fully. From it
// follow the size of the balloon (the lung), the bulge of the skin, the word for the state and the direction of the air.
// Own work, CC BY-SA 4.0, Oliver Jägle.

/** The state the status sentence names: skin not pulled, pulled halfway, pulled fully. */
export type State = "start" | "half" | "full";

/** Where the air flows after a move of the skin. */
export type Flow = "in" | "out" | "none";

/** The position within its limits 0 and 1; anything that is no number is 0. */
export function clamp(position: number): number {
  if (!Number.isFinite(position)) return 0;
  return Math.max(0, Math.min(1, position));
}

/** The size of the balloon as a factor: 0.4 with the skin at rest, 1 with the skin pulled fully, even steps between. */
export function balloonSize(position: number): number {
  return 0.4 + 0.6 * clamp(position);
}

/** The state of a position: the two ends count only when they are reached (within a twentieth). */
export function state(position: number): State {
  const p = clamp(position);
  if (p <= 0.05) return "start";
  if (p >= 0.95) return "full";
  return "half";
}

/** Where the air flows when the skin moves from one position to another: in when it is pulled further down. */
export function flow(before: number, after: number): Flow {
  const difference = clamp(after) - clamp(before);
  if (difference > 0) return "in";
  if (difference < 0) return "out";
  return "none";
}

/** The status sentence: the text with {zustand} replaced by the words of the position's state. */
export function statusText(text: string, states: Record<State, string>, position: number): string {
  return text.replace("{zustand}", states[state(position)]);
}

/** The measures of the drawing (viewBox 0 0 300 380) for a position. */
export interface Drawing {
  /** The balloon: an ellipse that hangs from the end of the tube at y = 128. */
  balloon: { cx: number; cy: number; rx: number; ry: number };
  /** The rubber skin: a path from rim to rim of the bottle, and the lowest point, where the knob sits. */
  skin: string;
  knobY: number;
}

const round = (value: number): number => Math.round(value * 10) / 10;

/** The drawing's measures: the balloon grows with its size, the skin bulges down up to 46 units. */
export function drawing(position: number): Drawing {
  const size = balloonSize(position);
  const rx = round(62 * size);
  const ry = round(76 * size);
  const depth = round(46 * clamp(position));
  return {
    balloon: { cx: 150, cy: round(128 + ry), rx, ry },
    // a quadratic curve reaches half the height of its control point
    skin: `M50 290 Q150 ${round(290 + 2 * depth)} 250 290`,
    knobY: round(290 + depth),
  };
}
