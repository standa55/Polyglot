<template>
  <button
    type="button"
    :class="[
      'state-layer relative inline-grid size-7 place-items-center rounded-full align-middle after:absolute after:-inset-2 after:rounded-full after:content-[\'\']',
      saved ? 'bg-secondary text-secondary-fg' : 'bg-primary text-primary-fg',
      saving && 'opacity-60',
    ]"
    :aria-label="`${label}: ${text}`"
    :title="label"
    :aria-disabled="saved || undefined"
    :aria-busy="saving || undefined"
    @click="emit('save')"
  >
    <component :is="saved ? Check : BookmarkPlus" class="size-4" aria-hidden="true" />
  </button>
</template>

<script setup lang="ts">
import { BookmarkPlus, Check } from "lucide-vue-next";
import { computed } from "vue";
import { t } from "../vue/i18n";

/** Save right after the word or the sentence it keeps, inside running text; a row of a list has `GameSave`. */
const props = defineProps<{ text: string; saved: boolean; saving?: boolean }>();
const emit = defineEmits<{ save: [] }>();
const label = computed(() => t(props.saved ? "web.translate.saved" : "web.translate.save"));
</script>
