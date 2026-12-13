<script setup lang="ts">
// The working model of breathing: a clear bottle (the chest) with a tube (the windpipe) and a balloon (the lung)
// inside, closed at the bottom by a rubber skin (the diaphragm) with a knob. The learner pulls the skin down with a
// slider or with "Einatmen" and lets it go with "Ausatmen": the balloon grows and air flows in, or it shrinks and air
// flows out. It shows what the page explains and is no exercise, so it has no check and emits nothing.
// Where the model does not fit the body stands in the page's text, not in the drawing.
// Own work, CC BY-SA 4.0, Oliver Jägle.
import { computed, onBeforeUnmount, onMounted, ref } from "vue";
import { clamp, drawing, flow, state, statusText, type Flow } from "./Lungenmodell.ts";

const props = defineProps<{
  /** What the drawing shows, for screen readers. */
  alt: string;
  /** The label of the slider that pulls the rubber skin. */
  slider: string;
  /** The label of the button that pulls the skin down, and of the one that lets it go. */
  breatheIn: string;
  breatheOut: string;
  /** The sentence about what the model shows, with {zustand} for the words of the state. */
  status: string;
  /** The words for the three states: skin at rest, pulled halfway, pulled fully. */
  states: { start: string; half: string; full: string };
}>();

const position = ref(0);
const air = ref<Flow>("none");
const shape = computed(() => drawing(position.value));
const now = computed(() => state(position.value));
const word = computed(() => props.states[now.value]);
const sentence = computed(() => statusText(props.status, props.states, position.value));

function set(next: number): void {
  const before = position.value;
  position.value = clamp(next);
  const direction = flow(before, position.value);
  if (direction !== "none") air.value = direction;
}

/** Stops a running move; set once the component is mounted. */
let stop: () => void = () => {};
/** A button: the skin moves to the end; in small steps once the component is mounted. */
let move: (target: number) => void = set;

/** The slider: the learner moves the skin by hand. */
function slide(event: Event): void {
  stop();
  set(Number((event.target as HTMLInputElement).value) / 100);
}

onMounted(() => {
  let frame = 0;
  stop = () => {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
  };
  // at once for those who want less motion
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  move = (target) => {
    stop();
    const step = (): void => {
      const rest = target - position.value;
      if (Math.abs(rest) <= 0.04) {
        frame = 0;
        return set(target);
      }
      set(position.value + Math.sign(rest) * 0.04);
      frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
  };
});

onBeforeUnmount(() => stop());
</script>

<template>
  <div class="lungenmodell">
    <svg class="lungenmodell-bild" viewBox="0 0 300 380" role="img" :aria-label="alt" focusable="false">
      <rect width="300" height="380" rx="12" fill="#f4f8fb" />
      <!-- the bottle: the chest -->
      <path
        d="M122 66 L122 92 Q122 108 96 116 Q50 130 50 170 L50 290 L250 290 L250 170 Q250 130 204 116 Q178 108 178 92 L178 66 Z"
        fill="#dcecf5"
      />
      <!-- the balloon: the lung -->
      <ellipse
        :cx="shape.balloon.cx"
        :cy="shape.balloon.cy"
        :rx="shape.balloon.rx"
        :ry="shape.balloon.ry"
        fill="#e8695c"
        stroke="#6e1a13"
        stroke-width="3"
      />
      <path
        d="M143 122 L157 122 L160 134 L140 134 Z"
        fill="#e8695c"
        stroke="#6e1a13"
        stroke-width="3"
        stroke-linejoin="round"
      />
      <!-- the tube: the windpipe -->
      <rect x="142" y="40" width="16" height="88" fill="#fff" stroke="#333" stroke-width="3" />
      <!-- the stopper -->
      <path
        d="M118 58 L182 58 L176 84 L124 84 Z"
        fill="#a9713f"
        stroke="#333"
        stroke-width="3"
        stroke-linejoin="round"
      />
      <rect x="143.5" y="56" width="13" height="30" fill="#fff" />
      <!-- the glass of the bottle, open at the bottom -->
      <path
        d="M122 84 L122 92 Q122 108 96 116 Q50 130 50 170 L50 290 M250 290 L250 170 Q250 130 204 116 Q178 108 178 92 L178 84"
        fill="none"
        stroke="#333"
        stroke-width="4"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
      <path d="M66 176 L66 262" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" />
      <!-- the rubber skin with its knob: the diaphragm -->
      <path :d="`${shape.skin} Z`" fill="#dcecf5" />
      <path :d="shape.skin" fill="none" stroke="#333" stroke-width="9" stroke-linecap="round" />
      <path :d="shape.skin" fill="none" stroke="#f0a030" stroke-width="5" stroke-linecap="round" />
      <path :d="`M150 ${shape.knobY + 6} L150 ${shape.knobY + 24}`" stroke="#333" stroke-width="3" />
      <circle cx="150" :cy="shape.knobY + 6" r="5" fill="#333" />
      <circle cx="150" :cy="shape.knobY + 30" r="8" fill="#f2d24b" stroke="#333" stroke-width="3" />
      <!-- the air: arrows into the tube or out of it -->
      <g
        v-if="air === 'in'"
        fill="#1f4e7a"
        stroke="#1f4e7a"
        stroke-width="4"
        stroke-linecap="round"
        stroke-linejoin="round"
      >
        <path d="M150 6 L150 22 M150 96 L150 108" fill="none" />
        <path d="M143 22 L157 22 L150 32 Z" />
        <path d="M145 108 L155 108 L150 116 Z" stroke-width="2" />
        <path d="M112 12 Q118 26 130 32 M188 12 Q182 26 170 32" fill="none" stroke-width="3" />
        <path d="M124 24 L133 34 L121 35 Z M176 24 L167 34 L179 35 Z" stroke-width="1.5" />
      </g>
      <g
        v-if="air === 'out'"
        fill="#1f4e7a"
        stroke="#1f4e7a"
        stroke-width="4"
        stroke-linecap="round"
        stroke-linejoin="round"
      >
        <path d="M150 34 L150 18 M150 116 L150 104" fill="none" />
        <path d="M143 18 L157 18 L150 8 Z" />
        <path d="M145 104 L155 104 L150 96 Z" stroke-width="2" />
        <path d="M130 34 Q118 28 114 16 M170 34 Q182 28 186 16" fill="none" stroke-width="3" />
        <path d="M108 20 L113 8 L120 18 Z M192 20 L187 8 L180 18 Z" stroke-width="1.5" />
      </g>
    </svg>
    <p class="lungenmodell-status" aria-live="polite">{{ sentence }}</p>
    <label class="lungenmodell-regler">
      <span>{{ slider }}</span>
      <input
        type="range"
        min="0"
        max="100"
        step="5"
        :value="Math.round(position * 100)"
        :aria-valuetext="word"
        @input="slide"
      />
    </label>
    <div class="lungenmodell-knoepfe">
      <button type="button" :disabled="now === 'full'" @click="move(1)">{{ breatheIn }}</button>
      <button type="button" :disabled="now === 'start'" @click="move(0)">{{ breatheOut }}</button>
    </div>
  </div>
</template>

<style scoped>
.lungenmodell {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.75rem;
}

.lungenmodell-bild {
  width: 100%;
  max-width: 17rem;
  height: auto;
  border: 1px solid var(--page-border);
  border-radius: 0.5rem;
}

.lungenmodell-status {
  margin: 0;
  min-height: 3em;
  color: var(--page-text);
  text-align: center;
}

.lungenmodell-regler {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  width: 100%;
  max-width: 22rem;
  color: var(--page-text);
}

.lungenmodell-regler input {
  width: 100%;
  min-height: 44px;
  margin: 0;
  accent-color: var(--page-accent);
}

.lungenmodell-knoepfe {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.5rem;
}

.lungenmodell-knoepfe button {
  min-height: 44px;
  padding: 0 1rem;
  border: 1px solid var(--page-accent);
  border-radius: 0.375rem;
  background: var(--page-accent);
  color: var(--page-on-accent);
  font: inherit;
  cursor: pointer;
}

.lungenmodell-knoepfe button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
