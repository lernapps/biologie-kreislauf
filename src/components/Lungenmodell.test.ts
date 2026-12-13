import { expect, test } from "vite-plus/test";
import source from "./Lungenmodell.vue?raw";
import { balloonSize, clamp, drawing, flow, state, statusText } from "./Lungenmodell.ts";

test("the position stays between 0 and 1", () => {
  expect(clamp(-0.3)).toBe(0);
  expect(clamp(1.7)).toBe(1);
  expect(clamp(0.35)).toBe(0.35);
  expect(clamp(Number.NaN)).toBe(0);
  expect(clamp(Number.POSITIVE_INFINITY)).toBe(0);
});

test("the further the skin is pulled, the bigger the balloon", () => {
  expect(balloonSize(0)).toBeCloseTo(0.4);
  expect(balloonSize(0.5)).toBeCloseTo(0.7);
  expect(balloonSize(1)).toBeCloseTo(1);
  expect(balloonSize(-2)).toBeCloseTo(0.4);
  expect(balloonSize(5)).toBeCloseTo(1);
  for (let step = 1; step <= 20; step++) expect(balloonSize(step / 20)).toBeGreaterThan(balloonSize((step - 1) / 20));
});

test("the state names the two ends and what lies between", () => {
  expect(state(0)).toBe("start");
  expect(state(0.05)).toBe("start");
  expect(state(0.1)).toBe("half");
  expect(state(0.5)).toBe("half");
  expect(state(0.9)).toBe("half");
  expect(state(0.95)).toBe("full");
  expect(state(1)).toBe("full");
  expect(state(3)).toBe("full");
});

test("the status sentence takes the words of the state", () => {
  const states = { start: "klein", half: "größer", full: "groß" };
  expect(statusText("Der Ballon ist {zustand}.", states, 0)).toBe("Der Ballon ist klein.");
  expect(statusText("Der Ballon ist {zustand}.", states, 0.5)).toBe("Der Ballon ist größer.");
  expect(statusText("Der Ballon ist {zustand}.", states, 1)).toBe("Der Ballon ist groß.");
});

test("air flows in when the skin goes down, out when it goes back", () => {
  expect(flow(0, 0.5)).toBe("in");
  expect(flow(1, 0.2)).toBe("out");
  expect(flow(0.4, 0.4)).toBe("none");
  expect(flow(1, 2)).toBe("none");
});

test("the balloon hangs from the tube and stays inside the bottle; the skin is flat at rest", () => {
  for (let step = 0; step <= 20; step++) {
    const { balloon, skin, knobY } = drawing(step / 20);
    expect(balloon.cy - balloon.ry).toBeCloseTo(128);
    expect(balloon.cx - balloon.rx).toBeGreaterThan(54);
    expect(balloon.cy + balloon.ry).toBeLessThan(knobY);
    expect(skin).toMatch(/^M50 290 Q150 [\d.]+ 250 290$/);
  }
  expect(drawing(0).skin).toBe("M50 290 Q150 290 250 290");
  expect(drawing(0).knobY).toBe(290);
  expect(drawing(1).knobY).toBe(336);
});

test("the drawing has no text, script, image or link, and the component no fixed German text", () => {
  const template = source.slice(source.indexOf("<template>"), source.indexOf("<style"));
  const svg = template.slice(template.indexOf("<svg"), template.indexOf("</svg>"));
  expect(svg.length).toBeGreaterThan(500);
  expect(svg).not.toMatch(/<(text|tspan|script|image|a|use|foreignObject)[\s>]/);
  expect(svg).not.toMatch(/https?:|href=|url\(/);
  // every text between tags is a prop in {{ }}
  const texts = template
    .replace(/<!--[\s\S]*?-->/g, "")
    .replace(/<[^>]*>/g, "\n")
    .split("\n");
  for (const text of texts.map((line) => line.trim()).filter(Boolean)) expect(text).toMatch(/^\{\{ \w+ \}\}$/);
});
