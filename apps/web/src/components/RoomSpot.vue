<template>
  <!-- One half of a room; two side by side make it whole. -->
  <svg viewBox="0 0 80 64" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    <path d="M0 0h80v50H0z" class="wall" /><path d="M0 50h80v14H0z" class="floor" /><path d="M0 48.500h80v2H0z" class="skirting" />
    <template v-if="spot === 0">
      <path d="M40 0v10" class="line" /><path d="M29 18q0-8 11-8t11 8z" class="gold" /><path d="M30 18h20l10 22H20z" class="glow" />
      <ellipse cx="40" cy="60" rx="32" ry="2.500" class="cast" /><path d="M14 38v22M66 38v22" class="leg" /><path d="M8 35h64v5H8z" class="wood" /><path d="M8 35h64v1.500H8z" class="lit" />
      <path d="M46 26h9v6q0 3-4.500 3T46 32zM55 28h2.500v3H55" class="paper" /><path d="M22 34.500q8 2 16 0l-2-3H24z" class="paper" /><circle cx="28" cy="30" r="3" class="clay" /><circle cx="33" cy="30" r="3" class="sage" />
    </template>
    <template v-else-if="spot === 1">
      <path d="M16 6h48v52H16z" class="wood" /><path d="M13 4h54v4H13z" class="wood dark" /><path d="M20 12h18v42H20zM42 12h18v42H42z" class="wood panel" /><path d="M23 16h12v14H23zM45 16h12v14H45z" class="pane" />
      <path d="M25 30v-6h3v6M31 30v-9h3v9M47 30v-8h4v8M53 30v-5h3v5" class="paper" /><path d="M35.500 34v5M44.500 34v5" class="knob" /><path d="M64 8v50h-4V8z" class="shade" /><path d="M18 58v4M62 58v4" class="leg" />
    </template>
    <template v-else-if="spot === 2">
      <path d="M20 8h22v16H20z" class="paper" /><path d="M22 10h18v12H22z" class="sage" /><path d="M22 22l7-7 5 4 3-2 3 5z" class="clay" />
      <ellipse cx="40" cy="60" rx="36" ry="3" class="cast" /><path d="M4 26q0-3 3-3t3 3v34H4zM71 36h5v24h-5z" class="wood dark" /><path d="M9 46h63v7H9z" class="wood" />
      <path d="M10 38h62v9H10z" class="paper" /><path d="M12 32q0-3 4-3h9q4 0 4 3v7H12z" class="light" /><path d="M30 36q22-4 43 0v12H30z" class="slate" /><path d="M30 36q22-4 43 0v2.500q-21-4-43 0z" class="light" /><path d="M44 38v10M58 38v10" class="fold" />
      <path d="M12 54h58v5H12z" class="dark-gap" />
    </template>
    <template v-else-if="spot === 3">
      <path d="M46 6h26v28H46z" class="light" /><path d="M48 8h22v24H48z" class="night" /><circle cx="63" cy="15" r="3.500" class="gold" /><path d="M59 6v28M46 20h26" class="mullion" />
      <ellipse cx="32" cy="61" rx="19" ry="2.500" class="cast" /><path d="M18 14v46M42 16v24" class="leg" /><path d="M18 18q12-3 24 0v5q-12-3-24 0zM18 27q12-3 24 0v4q-12-3-24 0z" class="wood" /><path d="M15 38h32v5H15z" class="clay" /><path d="M15 38h32v1.500H15z" class="lit" /><path d="M46 43v17M24 43v13" class="leg" />
    </template>
    <template v-else-if="spot === 4">
      <path d="M0 14h80M0 26h80M0 38h80M12 0v48M28 0v48M44 0v48M60 0v48M76 0v48" class="tiles" />
      <path d="M22 4h32v48H22z" class="dark-gap" /><path d="M20 2h36v3H20zM20 2h3v50h-3zM53 2h3v50h-3z" class="wood dark" />
      <path d="M23 5l20 5v52l-20-10z" class="light" /><path d="M27 12l12 3v14l-12-4zM27 31l12 4v18l-12-6z" class="door-panel" /><circle cx="39.500" cy="33" r="1.800" class="gold" />
    </template>
    <template v-else-if="spot === 5">
      <path d="M0 14h80M0 26h80M0 38h80M12 0v48M28 0v48M44 0v48M60 0v48M76 0v48" class="tiles" />
      <path d="M26 3h28v17H26z" class="light" /><path d="M28 5h24v13H28z" class="mirror" /><path d="M32 16l9-10M38 17l8-9" class="gleam" />
      <path d="M14 32h52v3.500H14z" class="wood" /><path d="M20 35v5M60 35v5" class="leg" /><path d="M19 32V22h3v-3h4v3h3v10z" class="sage" /><path d="M33 32v-7h9v7z" class="paper" /><path d="M36 25l-1-6M39 25l2-6" class="brush" /><path d="M48 32v-9q0-2 3-2h6q3 0 3 2v9z" class="clay" /><path d="M50 25h8v4h-8z" class="light" />
      <path d="M30 40h20v13H30z" class="paper" /><path d="M30 47h20" class="fold" />
    </template>
    <template v-else-if="spot === 6">
      <path d="M22 5h36v17H22z" class="gold-frame" /><path d="M24 7h32v13H24z" class="slate" /><path d="M24 20l10-8 7 5 6-4 9 7z" class="sage" />
      <ellipse cx="40" cy="60" rx="37" ry="3" class="cast" /><path d="M9 33q0-7 7-7h48q7 0 7 7v20H9z" class="clay" /><path d="M9 33q0-7 7-7h48q7 0 7 7-31-5-62 0z" class="lit" /><path d="M40 29v16" class="fold" />
      <path d="M13 42h27v9H13zM40 42h27v9H40z" class="clay seat" /><path d="M3 38q0-3 5-3t5 3v20H3zM67 38q0-3 5-3t5 3v20h-10z" class="clay arm" /><path d="M18 33h12v9H18z" transform="rotate(-8 24 38)" class="gold" /><path d="M9 58v3M71 58v3" class="leg" />
    </template>
    <template v-else>
      <path d="M26 16h28l14 34H12z" class="glow" /><ellipse cx="40" cy="60" rx="14" ry="2.500" class="cast" /><path d="M40 20v38" class="leg" /><path d="M31 58q9-4 18 0v2H31z" class="wood dark" /><path d="M30 5h20l6 16H24z" class="gold" /><path d="M30 5h7l-3 16H24z" class="lit" /><path d="M47 21v7" class="line" /><circle cx="47" cy="29" r="1.200" class="gold" />
      <path d="M62 60l-2-12h12l-2 12z" class="clay" /><path d="M66 48q-1-12-8-15 1 9 7 15M66 48q0-15 8-19 1 11-7 19" class="sage" />
    </template>
  </svg>
</template>

<script setup lang="ts">
/** Numbered as core numbers the places of the flat (`map/flat.ts`). */
defineProps<{ spot: number }>();
</script>

<style scoped>
path { stroke-linecap: round; stroke-linejoin: round; }
.wall { fill: color-mix(in srgb, var(--tone) 70%, var(--paper)); }
.floor { fill: color-mix(in srgb, var(--sand) 62%, var(--ink)); }
.skirting { fill: var(--paper); opacity: 0.7; }
.cast { fill: var(--ink); opacity: 0.35; }
.wood { fill: color-mix(in srgb, var(--sand) 82%, var(--clay)); }
.wood.dark { fill: color-mix(in srgb, var(--clay) 55%, var(--ink)); }
.wood.panel { fill: color-mix(in srgb, var(--sand) 90%, var(--light)); }
.leg { fill: none; stroke: color-mix(in srgb, var(--clay) 50%, var(--ink)); stroke-width: 3; }
.line { stroke: var(--ink); stroke-width: 1; }
.paper { fill: var(--paper); }
.light { fill: var(--light); }
.gold { fill: var(--gold); }
.gold-frame { fill: color-mix(in srgb, var(--gold) 80%, var(--ink)); }
.clay { fill: var(--clay); }
.clay.seat { fill: color-mix(in srgb, var(--clay) 88%, var(--light)); stroke: color-mix(in srgb, var(--clay) 60%, var(--ink)); stroke-width: 0.8; }
.clay.arm { fill: color-mix(in srgb, var(--clay) 82%, var(--ink)); }
.sage { fill: var(--sage); }
.slate { fill: var(--slate); }
.pane, .night { fill: color-mix(in srgb, var(--slate) 60%, var(--ink)); }
.mirror { fill: color-mix(in srgb, var(--slate) 45%, var(--light)); }
.gleam { stroke: var(--light); stroke-width: 1.5; }
.brush { stroke: var(--slate); stroke-width: 1.8; }
.dark-gap { fill: color-mix(in srgb, var(--ink) 80%, var(--slate)); }
.door-panel { fill: none; stroke: color-mix(in srgb, var(--paper) 60%, var(--ink)); stroke-width: 1; }
.lit { fill: var(--light); opacity: 0.25; }
.glow { fill: var(--gold); opacity: 0.18; }
.shade { fill: var(--ink); opacity: 0.2; }
.knob { stroke: var(--gold); stroke-width: 2; }
.fold { stroke: var(--ink); stroke-width: 0.9; opacity: 0.35; }
.mullion { stroke: var(--light); stroke-width: 1.6; }
.tiles { stroke: var(--light); stroke-width: 0.7; opacity: 0.35; }
</style>
