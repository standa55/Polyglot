<template>
  <!-- In a crate on the stall. Numbered as core numbers the goods (`map/stall.ts`). -->
  <svg viewBox="0 0 120 72" preserveAspectRatio="xMidYMax meet" aria-hidden="true">
    <g v-if="good < 2" :style="{ '--skin': good === 0 ? 'var(--color-thing-red)' : 'color-mix(in srgb, var(--color-thing-green) 75%, var(--gold))' }">
      <g v-for="[x, y, turn] in APPLES" :key="`${x}-${y}`" :transform="`translate(${x} ${y}) rotate(${turn})`">
        <path d="M0-9C-4-13-14-12-14-1-14 9-7 14 0 11 7 14 14 9 14-1 14-12 4-13 0-9z" class="skin" /><path d="M5 11.500C10 9 12 4 11-3 13 6 11 13 5 11.500z" class="shade" /><path d="M-9-4q1-4 5-4.500" class="shine" /><path d="M0-9q0-4 3-7" class="stem" /><path d="M1-12q5-5 10-2-5 4-10 2z" class="leaf" />
      </g>
    </g>
    <g v-else-if="good === 2">
      <g v-for="[y, turn] in [[24, -14], [34, -8], [44, -2]]" :key="y" :transform="`rotate(${turn} 60 ${y})`">
        <path :d="`M12 ${y}q2-9 14-9h68q12 0 14 9-2 9-14 9H26q-12 0-14-9z`" class="crust" /><path :d="`M14 ${y - 2}q3-6 12-6h68q9 0 12 6-46-4-92 0z`" class="shine-fill" />
        <path :d="`M28 ${y - 6}q8 3 9 9M45 ${y - 7}q8 3 9 9M62 ${y - 7}q8 3 9 9M79 ${y - 6}q8 3 9 9`" class="cut" />
      </g>
    </g>
    <g v-else-if="good === 3" class="rye">
      <path d="M14 46q0-28 40-28t40 28q0 12-12 12H26q-12 0-12-12z" class="crust" /><path d="M20 38q6-15 34-15 14 0 24 5-34-3-58 10z" class="shine-fill" /><path d="M36 26q8 6 8 16M52 23q8 6 8 18M68 25q7 6 7 16" class="cut" />
      <path d="M78 58V38q0-11 14-11t14 11v20z" class="crust" /><path d="M81 56V39q0-8 11-8t11 8v17z" class="crumb" /><path d="M87 40h1M94 37h1M97 45h1M88 49h1M94 52h1" class="seeds" />
    </g>
    <g v-else-if="good === 4">
      <path d="M12 38v12q0 10 48 10t48-10V38z" class="rind" /><ellipse cx="60" cy="38" rx="48" ry="14" class="mould" /><ellipse cx="54" cy="34" rx="30" ry="6" class="shine-fill" />
      <path d="M60 38l30 11-13 2.500z" class="gap" /><path d="M60 38v13l17 8.500V51z" class="paste" /><path d="M66 20l34-6 6 10-30 8z" class="mould" /><path d="M76 32l30-8v9l-30 8z" class="paste" /><path d="M66 20l10 12v9L66 29z" class="rind" />
    </g>
    <g v-else>
      <path d="M12 44 84 14q24 8 24 24z" class="hard top" /><path d="M12 44l96-6v18l-96 6z" class="hard" /><path d="M108 38v18l-10 .6V38.600z" class="shade" /><path d="M84 14q24 8 24 24l-8 .5q-1-13-22-22z" class="rind-hard" />
      <circle cx="34" cy="53" r="4" class="hole" /><circle cx="58" cy="48" r="3" class="hole" /><circle cx="76" cy="53" r="4.500" class="hole" /><circle cx="93" cy="45" r="2.500" class="hole" /><ellipse cx="62" cy="34" rx="6" ry="2.500" class="hole" /><ellipse cx="80" cy="27" rx="4" ry="2" class="hole" />
    </g>
    <path d="M4 56h112v14H4z" class="crate" /><path d="M4 62.500h112" class="slit" /><path d="M10 56h7v14h-7zM103 56h7v14h-7z" class="post" /><path d="M4 56h112v1.500H4z" class="lit" />
  </svg>
</template>

<script setup lang="ts">
const APPLES = [[42, 24, -8], [74, 22, 10], [26, 44, 6], [58, 42, -4], [92, 44, -10]];
defineProps<{ good: number }>();
</script>

<style scoped>
path { stroke-linecap: round; stroke-linejoin: round; }
.skin { fill: var(--skin); stroke: color-mix(in srgb, var(--skin) 70%, var(--ink)); stroke-width: 0.8; }
.shade { fill: var(--ink); opacity: 0.2; }
.shine { fill: none; stroke: var(--light); stroke-width: 2.2; opacity: 0.7; }
.shine-fill { fill: var(--light); opacity: 0.3; }
.stem { fill: none; stroke: color-mix(in srgb, var(--clay) 45%, var(--ink)); stroke-width: 1.8; }
.leaf { fill: var(--color-thing-green); }
.crust { fill: color-mix(in srgb, var(--gold) 72%, var(--clay)); stroke: color-mix(in srgb, var(--gold) 40%, var(--clay)); }
.cut { fill: none; stroke: var(--light); stroke-width: 2.5; opacity: 0.85; }
.rye .crust { fill: color-mix(in srgb, var(--clay) 62%, var(--ink)); stroke: color-mix(in srgb, var(--clay) 40%, var(--ink)); }
.rye .cut { stroke: color-mix(in srgb, var(--clay) 60%, var(--light)); }
.crumb { fill: color-mix(in srgb, var(--clay) 75%, var(--sand)); }
.seeds { stroke: var(--paper); stroke-width: 2; }
.rind { fill: color-mix(in srgb, var(--paper) 80%, var(--ink)); }
.mould { fill: var(--light); }
.paste { fill: color-mix(in srgb, var(--gold) 45%, var(--light)); }
.gap { fill: color-mix(in srgb, var(--ink) 60%, var(--sand)); }
.hard { fill: color-mix(in srgb, var(--color-monster-yellow) 62%, var(--sand)); }
.hard.top { fill: color-mix(in srgb, var(--color-monster-yellow) 70%, var(--light)); }
.rind-hard { fill: var(--clay); }
.hole { fill: color-mix(in srgb, var(--sand) 75%, var(--ink)); }
.crate { fill: color-mix(in srgb, var(--sand) 80%, var(--clay)); }
.post { fill: color-mix(in srgb, var(--sand) 65%, var(--ink)); }
.slit { stroke: var(--ink); stroke-width: 1.6; opacity: 0.6; }
.lit { fill: var(--light); opacity: 0.35; }
</style>
