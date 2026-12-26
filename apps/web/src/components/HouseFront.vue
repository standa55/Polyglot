<template>
  <!-- A town house from its street. -->
  <svg viewBox="0 0 120 64" preserveAspectRatio="xMidYMax meet" :style="{ '--wall': WALLS[look % 4] }" aria-hidden="true">
    <path v-if="look % 3 === 0" d="M8 24 20 6h80l12 18z" class="roof" />
    <path v-else-if="look % 3 === 1" d="M10 24V14h20l0-6h14l0 6h32l0-6h14l0 6h20v10z" class="roof" />
    <path v-else d="M8 24 34 8l26 16L86 8l26 16z" class="roof" />
    <path d="M12 23h96v41H12z" class="wall" /><path d="M92 23h16v41H92z" class="shade" /><path d="M10 22h100v3.500H10z" class="ledge" />
    <template v-for="x in [20, 36, 74, 90]" :key="x">
      <path :d="`M${x} 30h10v10h-10z`" :class="(x + look) % 4 === 0 ? 'pane lamp' : 'pane'" /><path :d="`M${x} 35h10M${x + 5} 30v10M${x - 1} 41h12`" class="frame" />
    </template>
    <template v-if="look % 2">
      <path d="M18 47h28v13H18zM74 47h28v13H74z" class="pane lamp" /><path d="M16 44h32l3 5H13zM72 44h32l3 5H69z" class="awning" />
    </template>
    <template v-else v-for="x in [20, 36, 74, 90]" :key="x">
      <path :d="`M${x} 47h10v10h-10z`" class="pane" /><path :d="`M${x} 52h10M${x + 5} 47v10M${x - 1} 58h12`" class="frame" />
    </template>
    <path d="M53 64V50q0-6 7-6t7 6v14z" class="door" /><circle cx="64" cy="55" r="1" class="knob" />
    <path d="M53 30h14v9H53z" class="pane" /><path d="M60 30v9M52 40h16" class="frame" />
  </svg>
</template>

<script setup lang="ts">
const WALLS = ["var(--paper)", "color-mix(in srgb, var(--clay) 80%, var(--light))", "color-mix(in srgb, var(--sand) 70%, var(--light))", "color-mix(in srgb, var(--sage) 65%, var(--light))"];
defineProps<{ look: number }>();
</script>

<style scoped>
.roof { fill: color-mix(in srgb, var(--clay) 62%, var(--ink)); }
.wall { fill: var(--wall); }
.shade { fill: var(--ink); opacity: 0.14; }
.ledge { fill: color-mix(in srgb, var(--wall) 65%, var(--ink)); }
.pane { fill: color-mix(in srgb, var(--slate) 80%, var(--ink)); }
.lamp { fill: var(--gold); }
.frame { fill: none; stroke: var(--light); stroke-width: 1.2; }
.awning { fill: var(--clay); }
.door { fill: color-mix(in srgb, var(--clay) 45%, var(--ink)); }
.knob { fill: var(--gold); }
</style>
