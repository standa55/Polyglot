<template>
  <!-- On a phone the rooms take the padding of the card too, or the words under the places would not fit. -->
  <div class="-mx-3 grid grid-cols-2 gap-1.5 sm:mx-0 sm:gap-2">
    <div v-for="(room, at) in game.rooms" :key="room.name" class="picture flex min-w-0 flex-col overflow-hidden rounded-2xl" :style="{ '--tone': TONES[at] }">
      <p class="name py-1 text-center text-sm font-bold">{{ room.name }}</p>
      <div class="relative isolate grid flex-1 grid-cols-2">
        <img :src="`/path/room-${at}.webp`" width="800" height="460" alt="" class="absolute inset-x-0 top-0 -z-10 w-full" />
        <button v-for="(spot, n) in room.spots" :key="spot" type="button" :class="['spot flex min-w-0 flex-col', { chosen: marks.includes(at * 2 + n), wrong: tried.includes(at * 2 + n) }]" :aria-pressed="marks.includes(at * 2 + n)" :aria-label="game.answers[at * 2 + n]" :disabled="disabled || tried.includes(at * 2 + n)" @click="emit('press', at * 2 + n)">
          <!-- Half of the picture behind. -->
          <span class="block aspect-[400/460] w-full" />
          <span class="says flex min-h-11 w-full flex-1 items-center justify-center py-1 text-center text-sm leading-tight font-medium [overflow-wrap:normal] max-[389px]:tracking-tighter">{{ spot }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { SceneGame } from "../lib/types";

const TONES = ["var(--sage)", "var(--slate)", "color-mix(in srgb, var(--slate) 50%, var(--sage))", "var(--clay)"];
defineProps<{ game: Extract<SceneGame, { kind: "flat" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
</script>

<style scoped>
.name { background: color-mix(in srgb, var(--tone) 55%, var(--ink)); color: var(--light); }
.says { background: var(--paper); color: var(--ink); }
.spot { position: relative; }
.spot:enabled:hover > :first-child { background: color-mix(in srgb, var(--light) 18%, transparent); }
.chosen .says { background: var(--gold); }
.chosen::after { position: absolute; inset: 0; border: 3px solid var(--gold); content: ""; }
.wrong > :first-child { background: color-mix(in srgb, var(--ink) 62%, transparent); }
.wrong .says { text-decoration: line-through; opacity: 0.6; }
</style>

<style scoped src="../styles/picture.css"></style>
