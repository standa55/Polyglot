<template>
  <div class="picture stall overflow-hidden rounded-2xl">
    <div class="awning h-5" aria-hidden="true" />
    <div class="grid gap-2 p-2 pt-3">
      <div v-for="(kinds, at) in game.goods" :key="kinds[0]" class="grid grid-cols-2 gap-2">
        <button v-for="(kind, n) in kinds" :key="kind" type="button" :class="['good flex min-w-0 flex-col items-center rounded-xl p-1', { chosen: marks.includes(at * 2 + n) }]" :aria-pressed="marks.includes(at * 2 + n)" :disabled="disabled" @click="emit('press', at * 2 + n)">
          <MarketGood class="h-14 w-full sm:h-24" :good="at * 2 + n" />
          <span class="says mt-1 flex w-full items-center justify-center gap-1 rounded-md px-1 py-0.5 text-center text-sm leading-tight font-semibold"><Check v-if="marks.includes(at * 2 + n)" class="size-4 shrink-0" aria-hidden="true" />{{ kind }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Check } from "lucide-vue-next";
import type { SceneGame } from "../lib/types";
import MarketGood from "./MarketGood.vue";

defineProps<{ game: Extract<SceneGame, { kind: "stall" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
</script>

<style scoped>
.stall { --tone: var(--slate); }
.awning {
  background: repeating-linear-gradient(90deg, var(--clay) 0 1.25rem, var(--paper) 1.25rem 2.5rem);
  box-shadow: 0 4px 8px color-mix(in srgb, var(--ink) 55%, transparent);
  mask: radial-gradient(0.625rem at 50% calc(100% - 0.625rem), black 98%, transparent) 0 0 / 1.25rem 100%, linear-gradient(black, black) 0 0 / 100% calc(100% - 0.625rem) no-repeat;
}
.says { background: var(--paper); color: var(--ink); }
.good:enabled:hover { filter: brightness(1.08); }
.chosen { outline: 3px solid var(--gold); }
.chosen .says { background: var(--gold); }
</style>

<style scoped src="../styles/picture.css"></style>
