<template>
  <!-- The learner stands at the bottom, facing up. Two streets cross the one ahead. -->
  <div class="picture town relative overflow-hidden rounded-2xl px-2 pt-2 pb-3">
    <div class="road ahead" aria-hidden="true" />
    <div v-for="street in STREETS" :key="street.first" class="relative grid grid-cols-[1fr_3rem_1fr] gap-y-8" :class="street.first === 0 && 'mt-3'">
      <div class="road across" aria-hidden="true" />
      <template v-for="row in street.rows" :key="row[0]">
        <button v-for="(house, at) in row" :key="house" type="button" class="house relative rounded-lg" :class="[at === 0 ? 'col-start-1' : 'col-start-3', { chosen: marks.includes(house), wrong: tried.includes(house) }]" :aria-pressed="marks.includes(house)" :aria-label="game.answers[house]" :disabled="disabled || tried.includes(house)" @click="emit('press', house)">
          <HouseFront class="h-14 w-full sm:h-20" :look="house" />
          <MapPin v-if="marks.includes(house)" class="pin absolute top-1/2 left-1/2 size-9 -translate-x-1/2 -translate-y-1/2" aria-hidden="true" />
          <X v-else-if="tried.includes(house)" class="pin absolute top-1/2 left-1/2 size-9 -translate-x-1/2 -translate-y-1/2" aria-hidden="true" />
        </button>
      </template>
    </div>
    <p class="here relative mx-auto mt-3 flex w-fit items-center gap-1 rounded-full px-3 py-1 text-sm font-semibold"><Navigation class="size-4 -rotate-45" fill="currentColor" aria-hidden="true" />{{ game.start }}</p>
  </div>
</template>

<script setup lang="ts">
import { MapPin, Navigation, X } from "lucide-vue-next";
import type { SceneGame } from "../lib/types";
import HouseFront from "./HouseFront.vue";

defineProps<{ game: Extract<SceneGame, { kind: "map" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
/**
 * Core numbers a house by its street (4), the turn (2) and the side (1). Having turned left one has the upper houses on
 * the right, having turned right on the left.
 */
const STREETS = [4, 0].map((first) => ({ first, rows: [[first + 1, first + 2], [first, first + 3]] }));
</script>

<style scoped>
.town { --tone: var(--sage); --asphalt: color-mix(in srgb, var(--slate) 55%, var(--paper)); }
.road { position: absolute; background: var(--asphalt); }
.road::after { position: absolute; content: ""; }
.ahead { inset: 0 calc(50% - 1.1rem); }
.ahead::after { inset: 0 calc(50% - 1px); background: repeating-linear-gradient(var(--light) 0 8px, transparent 8px 18px); }
.across { inset: calc(50% - 0.85rem) -0.5rem; }
.across::after { inset: calc(50% - 1px) 0; background: repeating-linear-gradient(90deg, var(--light) 0 8px, transparent 8px 18px); }
.house { filter: drop-shadow(0 3px 3px color-mix(in srgb, var(--ink) 50%, transparent)); }
.house:enabled:hover { filter: brightness(1.12); }
.chosen { outline: 3px solid var(--gold); outline-offset: 1px; }
.wrong > :first-child { opacity: 0.3; }
.pin { color: var(--ink); fill: var(--gold); stroke-width: 1.5; }
.here { background: var(--gold); color: var(--ink); }
</style>

<style scoped src="../styles/picture.css"></style>
