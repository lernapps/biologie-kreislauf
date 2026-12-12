<script setup lang="ts">
// The diagram of two invented pulse measurements (child A, child B) before, during and after a short effort. It shows
// what the page explains: how the pulse rises with effort and sinks again. It is no exercise, so it has no check.
// The measured values are the records of src/data/pulsmessung.yaml, all texts come as props. All values are invented.
// Own work, CC BY-SA 4.0, Oliver Jägle.
import { computed } from "vue";
import { axes, band, frame, minuteTicks, path, pulseTicks, x, y, type Phase } from "./PulsDiagramm.ts";

const props = defineProps<{
  /** What the diagram shows, for screen readers. */
  alt: string;
  /** The measured points: the minute and the pulse of child A and of child B. */
  points: { minute: number; pulseA: number; pulseB: number }[];
  /** The names of the two lines. */
  nameA: string;
  nameB: string;
  /** The phases of the experiment as shaded bands. */
  phases: { id: string; label: string; from: number; to: number }[];
  /** The titles of the axes. */
  minuteAxis: string;
  pulseAxis: string;
  /** The label of the table with the same values, and its column titles. */
  tableLabel: string;
  minuteColumn: string;
}>();

const a = computed(() => axes(props.points));
const bands = computed(() =>
  (props.phases as Phase[]).map((phase, i) => ({ ...phase, ...band(phase, a.value), shade: i % 2 === 0 })),
);
const lineA = computed(() => path(props.points, "pulseA", a.value));
const lineB = computed(() => path(props.points, "pulseB", a.value));
const ticksY = computed(() => pulseTicks(a.value).map((value) => ({ value, y: y(value, a.value) })));
const ticksX = computed(() => minuteTicks(a.value).map((value) => ({ value, x: x(value, a.value) })));
</script>

<template>
  <figure class="puls-diagramm">
    <svg viewBox="0 0 640 360" role="img" :aria-label="alt" focusable="false" class="puls-bild">
      <rect width="640" height="360" rx="10" class="puls-grund" />
      <g v-for="b in bands" :key="b.id">
        <rect
          :x="b.x"
          :y="frame.top"
          :width="b.width"
          :height="frame.bottom - frame.top"
          :class="b.shade ? 'puls-band-a' : 'puls-band-b'"
        />
        <text :x="b.x + b.width / 2" :y="frame.top + 22" text-anchor="middle" class="puls-phase">{{ b.label }}</text>
      </g>
      <g v-for="t in ticksY" :key="`y${t.value}`">
        <line :x1="frame.left" :x2="frame.right" :y1="t.y" :y2="t.y" class="puls-raster" />
        <text :x="frame.left - 8" :y="t.y + 7" text-anchor="end" class="puls-zahl">{{ t.value }}</text>
      </g>
      <g v-for="t in ticksX" :key="`x${t.value}`">
        <line :x1="t.x" :x2="t.x" :y1="frame.bottom" :y2="frame.bottom + 6" class="puls-achse" />
        <text :x="t.x" :y="frame.bottom + 26" text-anchor="middle" class="puls-zahl">{{ t.value }}</text>
      </g>
      <line :x1="frame.left" :x2="frame.right" :y1="frame.bottom" :y2="frame.bottom" class="puls-achse" />
      <line :x1="frame.left" :x2="frame.left" :y1="frame.top" :y2="frame.bottom" class="puls-achse" />
      <text :x="(frame.left + frame.right) / 2" y="350" text-anchor="middle" class="puls-titel">{{ minuteAxis }}</text>
      <text
        x="14"
        :y="(frame.top + frame.bottom) / 2"
        text-anchor="middle"
        class="puls-titel"
        :transform="`rotate(-90 14 ${(frame.top + frame.bottom) / 2})`"
      >
        {{ pulseAxis }}
      </text>
      <path
        :d="lineB"
        fill="none"
        class="puls-linie-b"
        stroke-width="3.5"
        stroke-dasharray="9 6"
        stroke-linejoin="round"
      />
      <path :d="lineA" fill="none" class="puls-linie-a" stroke-width="3.5" stroke-linejoin="round" />
      <g v-for="p in points" :key="`a${p.minute}`">
        <circle :cx="x(p.minute, a)" :cy="y(p.pulseA, a)" r="5.5" class="puls-punkt-a" />
        <rect :x="x(p.minute, a) - 5" :y="y(p.pulseB, a) - 5" width="10" height="10" class="puls-punkt-b" />
      </g>
    </svg>
    <ul class="puls-legende">
      <li>
        <svg viewBox="0 0 40 14" width="40" height="14" aria-hidden="true">
          <line x1="2" y1="7" x2="38" y2="7" class="puls-linie-a" stroke-width="3.5" />
          <circle cx="20" cy="7" r="5" class="puls-punkt-a" />
        </svg>
        {{ nameA }}
      </li>
      <li>
        <svg viewBox="0 0 40 14" width="40" height="14" aria-hidden="true">
          <line x1="2" y1="7" x2="38" y2="7" class="puls-linie-b" stroke-width="3.5" stroke-dasharray="7 4" />
          <rect x="15" y="2" width="10" height="10" class="puls-punkt-b" />
        </svg>
        {{ nameB }}
      </li>
    </ul>
    <details class="puls-tabelle">
      <summary>{{ tableLabel }}</summary>
      <table>
        <thead>
          <tr>
            <th scope="col">{{ minuteColumn }}</th>
            <th scope="col">{{ nameA }}</th>
            <th scope="col">{{ nameB }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in points" :key="p.minute">
            <th scope="row">{{ p.minute }}</th>
            <td>{{ p.pulseA }}</td>
            <td>{{ p.pulseB }}</td>
          </tr>
        </tbody>
      </table>
    </details>
  </figure>
</template>

<style scoped>
.puls-diagramm {
  margin: 0;
}

.puls-bild {
  width: 100%;
  height: auto;
  max-width: 40rem;
}

.puls-grund {
  fill: var(--page-surface);
}

.puls-band-a {
  fill: #f2b8a0;
  opacity: 0.35;
}

.puls-band-b {
  fill: #b9d3ec;
  opacity: 0.35;
}

.puls-raster {
  stroke: var(--page-border);
  stroke-width: 1;
}

.puls-achse {
  stroke: var(--page-text);
  stroke-width: 2;
}

.puls-zahl {
  fill: var(--page-text);
  font-size: 21px;
}

.puls-titel {
  fill: var(--page-text);
  font-size: 22px;
  font-weight: 600;
}

.puls-phase {
  fill: var(--page-text);
  font-size: 21px;
  font-weight: 600;
}

.puls-linie-a {
  stroke: #b3361f;
}

.puls-linie-b {
  stroke: #1f5f8b;
}

.puls-punkt-a {
  fill: #b3361f;
  stroke: var(--page-surface);
  stroke-width: 1.5;
}

.puls-punkt-b {
  fill: #1f5f8b;
  stroke: var(--page-surface);
  stroke-width: 1.5;
}

.puls-legende {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem 1.5rem;
  margin: 0.5rem 0;
  padding: 0;
  list-style: none;
  color: var(--page-text);
}

.puls-legende li {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.puls-tabelle summary {
  min-height: 44px;
  display: flex;
  align-items: center;
  cursor: pointer;
  color: var(--page-text);
}

.puls-tabelle table {
  border-collapse: collapse;
  color: var(--page-text);
}

.puls-tabelle th,
.puls-tabelle td {
  border: 1px solid var(--page-border);
  padding: 0.25rem 0.75rem;
  text-align: right;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .puls-linie-a {
    stroke: #ff9a80;
  }

  :root:not([data-theme="light"]) .puls-punkt-a {
    fill: #ff9a80;
  }

  :root:not([data-theme="light"]) .puls-linie-b {
    stroke: #8cc8ff;
  }

  :root:not([data-theme="light"]) .puls-punkt-b {
    fill: #8cc8ff;
  }

  :root:not([data-theme="light"]) .puls-band-a,
  :root:not([data-theme="light"]) .puls-band-b {
    opacity: 0.18;
  }
}
</style>
