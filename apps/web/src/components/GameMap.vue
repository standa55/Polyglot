<template>
  <!-- The learner stands at the bottom, facing up. Two streets cross the one ahead. -->
  <div class="picture relative mx-auto aspect-[860/1040] w-full max-w-md overflow-hidden rounded-2xl [--tone:var(--sage)]">
    <img src="/path/town.webp" width="860" height="1040" alt="" class="absolute inset-0 size-full" />
    <button v-for="[house, left, top] in HOUSES" :key="house" type="button" class="house absolute h-[20%] w-[32%] rounded-lg" :class="{ chosen: marks.includes(house), wrong: tried.includes(house) }" :style="{ left: `${left}%`, top: `${top}%` }" :aria-pressed="marks.includes(house)" :aria-label="game.answers[house]" :disabled="disabled || tried.includes(house)" @click="emit('press', house)">
      <MapPin v-if="marks.includes(house)" class="pin mx-auto size-10" aria-hidden="true" />
      <X v-else-if="tried.includes(house)" class="mx-auto size-10" aria-hidden="true" />
    </button>
    <p class="here absolute bottom-1 left-1/2 -translate-x-1/2 rounded-full px-3 py-0.5 text-sm font-semibold whitespace-nowrap">{{ game.start }}</p>
  </div>
</template>

<script setup lang="ts">
import { MapPin, X } from "lucide-vue-next";
import type { SceneGame } from "../lib/types";

defineProps<{ game: Extract<SceneGame, { kind: "map" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
/**
 * Where `town.py` puts each house, in hundredths of the picture. Core numbers a house by its street (4), the turn (2) and
 * the side (1): having turned left one has the upper houses on the right, having turned right on the left.
 */
const LEFT = 9;
const RIGHT = 59;
const HOUSES = [
  [5, LEFT, 4], [6, RIGHT, 4],
  [4, LEFT, 28], [7, RIGHT, 28],
  [1, LEFT, 51], [2, RIGHT, 51],
  [0, LEFT, 75], [3, RIGHT, 75],
] as const;
</script>

<style scoped>
.house:enabled:hover { background: color-mix(in srgb, var(--light) 18%, transparent); }
.chosen { outline: 3px solid var(--gold); }
.wrong { background: color-mix(in srgb, var(--ink) 62%, transparent); color: var(--light); }
.pin { color: var(--ink); fill: var(--gold); stroke-width: 1.5; }
.here { background: var(--gold); color: var(--ink); }
</style>

<style scoped src="../styles/picture.css"></style>
