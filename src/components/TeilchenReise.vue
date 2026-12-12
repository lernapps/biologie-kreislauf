<script setup lang="ts">
// The journey of the nutrient particle from Jona's sandwich through the digestive organs. The learner sends the particle
// from organ to organ with "Weiter" and "Zurück"; the particle's size shows how far the bread is broken down. It is the
// input of a task (TeilchenReise.ts): it emits the organ where the particle stands. Own work, CC BY-SA 4.0, Oliver Jägle.
import { computed, ref } from "vue";
import { generate } from "./TeilchenReise.ts";

const props = defineProps<{
  /** The tasks: each describes what happens in one organ, in the order of the task numbers. */
  tasks: { text: string; station: string }[];
  /** The organs of the journey in order, the records of the data file. */
  stations: { id: string; label: string; size: number; hereHappens: string }[];
  /** The app's messages for the typical mistakes. */
  messages: { tooEarly: string; tooLate: string };
  /** The name of the particle, for the buttons and the status. */
  particle: string;
  /** The label of the button to the next organ and to the one before. */
  next: string;
  back: string;
  /** The sentence about where the particle is, with {organ}. */
  status: string;
  /** What the drawing shows, for screen readers. */
  alt: string;
  /** The task number, which the explainer gives. */
  seed: number;
  /** Whether the explainer checked the answer the journey gives now. */
  checked: boolean;
}>();
const emit = defineEmits<{ answer: [{ station: string } | undefined] }>();

const task = computed(() => generate(props.seed, props));
const position = ref(0);
const current = computed(() => props.stations[position.value]);
const statusText = computed(() => props.status.replace("{organ}", current.value?.label ?? ""));
const taskText = computed(() => props.tasks[task.value.index]?.text ?? "");

function go(step: number): void {
  const next = Math.max(0, Math.min(props.stations.length - 1, position.value + step));
  if (next === position.value) return;
  position.value = next;
  emit("answer", { station: props.stations[next]?.id ?? "" });
}
// the particle's size in px: the bigger the piece, the bigger the particle
const size = (value: number) => 14 + value * 7;
</script>

<template>
  <div class="reise">
    <p class="reise-aufgabe">{{ taskText }}</p>
    <ol class="reise-weg" :aria-label="alt">
      <li
        v-for="(s, i) in stations"
        :key="s.id"
        class="reise-halt"
        :class="{ 'reise-hier': i === position }"
        :aria-current="i === position ? 'step' : undefined"
      >
        <span class="reise-spur"></span>
        <span class="reise-platz">
          <span
            v-if="i === position"
            class="reise-teilchen"
            :style="{ width: size(s.size) + 'px', height: size(s.size) * 0.85 + 'px' }"
          >
            <span class="reise-auge"></span><span class="reise-auge"></span>
          </span>
        </span>
        <span class="reise-name">{{ s.label }}</span>
      </li>
    </ol>
    <p class="reise-status" aria-live="polite">{{ statusText }}</p>
    <div class="reise-knoepfe">
      <button type="button" :disabled="position === 0" @click="go(-1)">{{ back }}</button>
      <button type="button" :disabled="position === stations.length - 1" @click="go(1)">{{ next }}</button>
    </div>
  </div>
</template>

<style scoped>
.reise {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.reise-aufgabe {
  margin: 0;
  font-weight: 600;
}

.reise-weg {
  display: flex;
  flex-direction: column;
  margin: 0;
  padding: 0.5rem 0.75rem;
  list-style: none;
  border: 1px solid var(--page-border);
  border-radius: 0.5rem;
  background: var(--page-surface);
}

.reise-halt {
  position: relative;
  display: grid;
  grid-template-columns: 1.5rem 3.5rem 1fr;
  align-items: center;
  min-height: 3rem;
}

.reise-spur {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0.65rem;
  width: 0.25rem;
  background: var(--page-border);
}

.reise-halt:first-child .reise-spur {
  top: 50%;
}

.reise-halt:last-child .reise-spur {
  bottom: 50%;
}

.reise-platz {
  grid-column: 2;
  display: flex;
  justify-content: center;
}

.reise-name {
  grid-column: 3;
  padding: 0.25rem 0.5rem;
  border-radius: 0.25rem;
}

.reise-hier .reise-name {
  font-weight: 700;
  border: 2px solid var(--page-accent);
}

.reise-teilchen {
  display: inline-flex;
  align-items: center;
  justify-content: space-evenly;
  background: #d9a441;
  border: 2px solid #333;
  border-radius: 45% 55% 50% 50%;
}

.reise-auge {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: #222;
}

.reise-status {
  margin: 0;
  color: var(--page-muted);
}

.reise-knoepfe {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.reise-knoepfe button {
  min-height: 44px;
  padding: 0 1rem;
  border: 1px solid var(--page-accent);
  border-radius: 0.375rem;
  background: var(--page-accent);
  color: var(--page-on-accent);
  font: inherit;
  cursor: pointer;
}

.reise-knoepfe button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
