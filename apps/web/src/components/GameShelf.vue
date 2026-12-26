<template>
  <!-- Two boards of a store room, the backpacks standing on them. -->
  <ul class="picture store grid grid-cols-4 gap-y-4 rounded-2xl px-2 pt-2 pb-4">
    <li v-for="(thing, index) in game.things" :key="index" class="board">
      <button type="button" class="flex w-full items-end justify-center rounded-xl transition-opacity duration-300 enabled:hover:brightness-110 motion-reduce:transition-none" :class="gone(index) && 'opacity-20 grayscale'" :aria-pressed="gone(index)" :aria-label="game.answers[index]" :disabled="disabled || tried.includes(index)" @click="emit('press', index)">
        <BackpackIcon class="h-24 w-18 max-w-full" v-bind="thing" />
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

<style scoped>
.store { --tone: var(--slate); }
.board { position: relative; }
.board::after {
  position: absolute;
  inset: 100% -0.5rem auto;
  height: 0.5rem;
  background: linear-gradient(var(--sand), color-mix(in srgb, var(--sand) 60%, var(--ink)));
  box-shadow: 0 5px 8px color-mix(in srgb, var(--ink) 45%, transparent);
  content: "";
}
</style>

<style scoped src="../styles/picture.css"></style>
