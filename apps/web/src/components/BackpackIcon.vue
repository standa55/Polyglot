<template>
  <!-- Its colours are those of `.picture`, so it stands inside one. -->
  <svg viewBox="0 0 72 96" :style="{ '--bag': BAGS[color] }" aria-hidden="true">
    <ellipse cx="36" cy="92.500" :rx="large ? 30 : 23" ry="3" class="cast" />
    <!-- What is inside sticks out of the top: a small one stands lower on the same shelf. -->
    <g :transform="large ? undefined : 'translate(0 20)'">
      <g v-if="inside === 'umbrella'">
        <path d="M43 32l5-20h7l5 20z" class="fabric" /><path d="M51.500 12v18M48.500 12l-2.500 18M54.500 12l2.500 18" class="fold" />
        <path d="M51.500 13V6a5 5 0 0 1 10 0v2" class="handle" /><path d="M50.500 12V7" class="shine" />
      </g>
      <g v-if="inside === 'book'" transform="rotate(9 50 20)">
        <path d="M37 6h24v26H37z" class="cover" /><path d="M41 3.500h19.500v26H41z" class="pages" /><path d="M58 4v26M60 4v26" class="leaf" />
        <path d="M37 6q0-3 4-3h2v28h-6z" class="cover" /><path d="M46 10h9M46 14h9M46 18h6" class="print" />
      </g>
      <g v-if="inside === 'headphones'">
        <path d="M20 24v-6a16 14 0 0 1 32 0v6" class="band" /><path d="M23 14a14 12 0 0 1 14-9" class="shine" />
        <rect x="15" y="17" width="10" height="15" rx="5" class="cup" /><rect x="47" y="17" width="10" height="15" rx="5" class="cup" />
        <path d="M17.500 21v7M49.500 21v7" class="shine" />
      </g>
    </g>
    <g v-if="large">
      <path d="M30 27v-3q0-5 6-5t6 5v3" class="loop" />
      <path d="M9 57q-4 0-4 5v20q0 5 5 5h4V57zM63 57q4 0 4 5v20q0 5-5 5h-4V57z" class="deep" /><path d="M6 64h7M59 64h7" class="seam" />
      <path d="M12 38h48v45q0 9-9 9H21q-9 0-9-9z" class="bag" />
      <path d="M12 38h7v53q-7-1-7-8z" class="lit" /><path d="M51 38h9v45q0 9-9 9z" class="shade" />
      <path v-if="detail === 'stripe'" d="M12 51h48v9H12z" class="mark" /><path v-if="detail === 'star'" :d="STAR" transform="translate(36 56.500) scale(1.150)" class="mark" />
      <path d="M17 67h38v15q0 5-5 5H22q-5 0-5-5z" class="deep" /><path d="M17 67h38v5q-19 5-38 0z" class="lid" /><path d="M20 75v7q0 2 2 2h28" class="seam" />
      <path d="M22 38v13M50 38v13" class="strap" /><path d="M20 47h4v5h-4zM48 47h4v5h-4z" class="buckle" />
      <path d="M17 25h38q8 0 8 9v6q0 4-4 4H13q-4 0-4-4v-6q0-9 8-9z" class="lid" /><path d="M17 25h38q6 0 7.500 5-26-3-53 0Q11 25 17 25z" class="lit" />
      <path d="M12 41h48" class="seam" />
    </g>
    <g v-else>
      <path d="M31 47v-3q0-4 5-4t5 4v3" class="loop" />
      <path d="M16 66q0-21 20-21t20 21v18q0 8-8 8H24q-8 0-8-8z" class="bag" />
      <path d="M16 66q0-14 9-19-3 7-3 19v26q-6-1-6-8z" class="lit" /><path d="M47 47q9 5 9 19v18q0 8-8 8z" class="shade" />
      <path d="M21 63q0-13 15-13t15 13" class="zip" /><path d="M51 62v4" class="tag" />
      <path v-if="detail === 'stripe'" d="M16 64h40v7.500H16z" class="mark" /><path v-if="detail === 'star'" :d="STAR" transform="translate(36 65)" class="mark" />
      <path d="M22 75h28v9q0 4-4 4H26q-4 0-4-4z" class="deep" /><path d="M24 78h24" class="zip" /><path d="M45 78v4" class="tag" />
    </g>
  </svg>
</template>

<script setup lang="ts">
import { computed } from "vue";

const STAR = "M0-7 2-2.300 7-2 3.100 1.200 4.400 6 0 3.300-4.400 6-3.100 1.200-7-2-2-2.300z";
const BAGS: Record<string, string> = {
  blue: "var(--color-thing-blue)",
  red: "var(--color-thing-red)",
  green: "var(--color-thing-green)",
};
const props = defineProps<{ color: string; size: string; detail: string; inside: string }>();
const large = computed(() => props.size === "large");
</script>

<style scoped>
path { stroke-linecap: round; stroke-linejoin: round; }
.cast { fill: var(--ink); opacity: 0.45; }
.bag { fill: var(--bag); }
.deep { fill: color-mix(in srgb, var(--bag) 74%, var(--ink)); }
.lid { fill: color-mix(in srgb, var(--bag) 86%, var(--ink)); }
.lit { fill: var(--light); opacity: 0.16; }
.shade { fill: var(--ink); opacity: 0.2; }
.mark { fill: var(--light); }
.seam { fill: none; stroke: var(--light); stroke-width: 0.8; stroke-dasharray: 2 2; opacity: 0.55; }
.zip { fill: none; stroke: color-mix(in srgb, var(--bag) 45%, var(--ink)); stroke-width: 1.6; }
.tag { stroke: var(--gold); stroke-width: 2.2; }
.strap { stroke: color-mix(in srgb, var(--bag) 50%, var(--ink)); stroke-width: 3.5; stroke-linecap: butt; }
.buckle { fill: var(--gold); }
.loop { fill: none; stroke: color-mix(in srgb, var(--bag) 60%, var(--ink)); stroke-width: 3.5; }
.fabric { fill: color-mix(in srgb, var(--paper) 80%, var(--slate)); }
.fold { fill: none; stroke: var(--ink); opacity: 0.4; }
.handle { fill: none; stroke: var(--gold); stroke-width: 4; }
.shine { fill: none; stroke: var(--light); stroke-width: 1.2; opacity: 0.6; }
.cover { fill: var(--clay); }
.pages { fill: var(--light); }
.leaf { stroke: var(--ink); stroke-width: 0.6; opacity: 0.3; }
.print { stroke: var(--ink); stroke-width: 1.4; opacity: 0.6; }
.band { fill: none; stroke: var(--paper); stroke-width: 3.5; }
.cup { fill: color-mix(in srgb, var(--paper) 70%, var(--ink)); }
</style>
