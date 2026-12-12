import { expect, test } from "vite-plus/test";
import source from "./PulsDiagramm.vue?raw";
import { axes, band, frame, minuteTicks, path, pulseTicks, x, y, type Point } from "./PulsDiagramm.ts";

const points: Point[] = [
  { minute: 0, pulseA: 84, pulseB: 72 },
  { minute: 2, pulseA: 85, pulseB: 73 },
  { minute: 4, pulseA: 150, pulseB: 142 },
  { minute: 10, pulseA: 84, pulseB: 72 },
];

test("the axes round the pulse outwards and end at the last minute", () => {
  expect(axes(points)).toEqual({ minuteMax: 10, pulseMin: 60, pulseMax: 160 });
  expect(axes([])).toEqual({ minuteMax: 10, pulseMin: 60, pulseMax: 160 });
});

test("minutes run to the right and a higher pulse is higher up", () => {
  const a = axes(points);
  expect(x(0, a)).toBe(frame.left);
  expect(x(10, a)).toBe(frame.right);
  expect(y(a.pulseMin, a)).toBe(frame.bottom);
  expect(y(a.pulseMax, a)).toBe(frame.top);
  expect(y(150, a)).toBeLessThan(y(84, a));
});

test("a path starts with M and has one point per measurement", () => {
  const d = path(points, "pulseA", axes(points));
  expect(d.startsWith("M")).toBe(true);
  expect(d.match(/[ML]/g)?.length).toBe(points.length);
});

test("the ticks cover the axes", () => {
  const a = axes(points);
  expect(pulseTicks(a)).toEqual([60, 80, 100, 120, 140, 160]);
  expect(minuteTicks(a)).toEqual([0, 2, 4, 6, 8, 10]);
});

test("a phase becomes a band inside the frame", () => {
  const a = axes(points);
  const b = band({ id: "belastung", label: "Belastung", from: 2, to: 4 }, a);
  expect(b.x).toBeGreaterThan(frame.left);
  expect(b.x + b.width).toBeLessThan(frame.right);
  expect(band({ id: "x", label: "x", from: -5, to: 50 }, a).width).toBe(frame.right - frame.left);
});

test("the drawing has no script, link or fixed text", () => {
  expect(source).not.toMatch(/<script[^>]*src|https?:|<a /);
});
