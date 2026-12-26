<template>
  <!-- With room at its right for its shadow. -->
  <img :src="`/path/bag-${number}.webp`" width="340" height="400" alt="" />
</template>

<script setup lang="ts">
/** Drawn by `scripts/game-pictures/backpacks.py`, numbered as core `map/shelf.ts` has them. */
defineProps<{ number: number }>();
</script>
