<template>
  <ul class="relative isolate mx-auto grid aspect-[1040/800] w-full max-w-xl grid-cols-4 grid-rows-2 overflow-hidden rounded-2xl">
    <li class="contents" aria-hidden="true"><img src="/path/shelf.webp" width="1040" height="800" alt="" class="absolute inset-0 -z-10 size-full" /></li>
    <li v-for="(_, index) in game.things" :key="index">
      <button type="button" class="relative size-full rounded-xl enabled:hover:brightness-110" :aria-pressed="gone(index)" :aria-label="game.answers[index]" :disabled="disabled || tried.includes(index)" @click="emit('press', index)">
        <!-- As `draw.py` cut it out: 340 by 400 of a cell of 260 by 400, 20 to its left. -->
        <BackpackIcon class="pointer-events-none absolute top-0 -left-[7.692%] h-full w-[130.769%] max-w-none transition-opacity duration-300 motion-reduce:transition-none" :class="gone(index) && 'opacity-15'" :number="index" />
      </button>
    </li>
  </ul>
</template>

<script setup lang="ts">
import type { SceneGame } from "../lib/types";
import BackpackIcon from "./BackpackIcon.vue";

const props = defineProps<{ game: Extract<SceneGame, { kind: "shelf" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
const gone = (index: number) => props.marks.includes(index) || props.tried.includes(index);
</script>
