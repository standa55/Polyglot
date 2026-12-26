<template>
  <!-- Sheets of a calendar, the learner's own plans written on them. -->
  <div class="picture desk grid grid-cols-4 gap-2 rounded-2xl p-3 sm:grid-cols-7">
    <component :is="day.plan ? 'p' : 'button'" v-for="(day, index) in game.days" :key="day.short" :type="day.plan ? undefined : 'button'" :class="['sheet flex min-h-20 min-w-0 flex-col overflow-hidden rounded-md text-center text-sm', { busy: day.plan, chosen: marks.includes(index), wrong: tried.includes(index) }]" :aria-pressed="day.plan ? undefined : marks.includes(index)" :aria-label="day.plan ? undefined : game.answers[index]" :disabled="day.plan ? undefined : disabled || tried.includes(index)" @click="day.plan || emit('press', index)">
      <b class="head block w-full py-0.5">{{ day.short }}</b>
      <span class="flex w-full flex-1 flex-col items-center justify-center leading-tight">
        <template v-if="day.plan"><component :is="PLANS[day.about ?? '']" class="size-6" aria-hidden="true" />{{ day.plan }}</template>
        <Check v-else-if="marks.includes(index)" class="tick size-9" aria-hidden="true" />
        <X v-else-if="tried.includes(index)" class="size-8" aria-hidden="true" />
      </span>
    </component>
  </div>
</template>

<script setup lang="ts">
import { Briefcase, Check, Dumbbell, UtensilsCrossed, X } from "lucide-vue-next";
import type { Component } from "vue";
import type { SceneGame } from "../lib/types";

const PLANS: Record<string, Component> = { work: Briefcase, sport: Dumbbell, family: UtensilsCrossed };
defineProps<{ game: Extract<SceneGame, { kind: "week" }>; marks: number[]; tried: number[]; disabled?: boolean }>();
const emit = defineEmits<{ press: [index: number] }>();
</script>

<style scoped>
.desk { --tone: var(--clay); }
.sheet { background: linear-gradient(var(--light), var(--paper)); color: var(--ink); box-shadow: 0 3px 6px color-mix(in srgb, var(--ink) 50%, transparent); }
.head { background: color-mix(in srgb, var(--clay) 70%, var(--ink)); color: var(--light); }
button.sheet:enabled:hover { filter: brightness(1.05); }
.busy { background: color-mix(in srgb, var(--paper) 72%, var(--slate)); }
.busy .head { background: color-mix(in srgb, var(--slate) 70%, var(--ink)); }
.chosen { outline: 3px solid var(--gold); }
.tick { color: color-mix(in srgb, var(--color-thing-green) 70%, var(--ink)); stroke-width: 3; }
.wrong { opacity: 0.45; }
</style>

<style scoped src="../styles/picture.css"></style>
