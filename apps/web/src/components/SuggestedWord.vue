<template>
  <component :is="sentence ? 'div' : 'li'" class="break-words text-base">
    <component :is="sentence ? 'span' : 'b'" :lang="lang">{{ word }}</component>
    <!-- Right after its word: at the end of the row it was unclear which line it saved, and a pill with a name was too big (owner, 2026-12-25). -->
    <RoundSave class="mx-2" :text="word" :saved="saved" :saving="saving" @save="emit('save')" />
    <span v-if="$slots.default" class="text-sm"><slot /></span>
    <LimitNotice v-if="failed && limit" class="mt-2" :reset-at="limit.resetAt" />
    <p v-else-if="failed" role="alert" class="text-sm text-danger">{{ t("web.common.error") }}</p>
  </component>
</template>

<script setup lang="ts">
import { t } from "../vue/i18n";
import LimitNotice from "./LimitNotice.vue";
import RoundSave from "./RoundSave.vue";

/** A word or a sentence the app suggests, with its own Save: nothing the learner may want to keep is only to be read. */
defineProps<{
  word: string;
  lang: string;
  saved: boolean;
  saving: boolean;
  failed: boolean;
  limit: { resetAt?: string } | null;
  /** A sentence that stands alone, not a line of a list. */
  sentence?: boolean;
}>();
const emit = defineEmits<{ save: [] }>();
</script>
