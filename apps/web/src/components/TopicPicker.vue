<template>
  <div>
    <p id="path-topics-text" class="text-base">{{ t("web.path.topics.text") }}</p>
    <div class="mt-5 flex flex-wrap gap-2" role="group" aria-labelledby="path-topics-text">
      <ToggleChip v-for="topic in offered" :key="topic" :pressed="myTopics.includes(topic)" :disabled="full && !myTopics.includes(topic)" class="max-w-full" @click="picker.toggle(topic)">
        <span class="min-w-0 break-words">{{ topicName(topic) }}</span>
      </ToggleChip>
    </div>
    <form class="mt-6" @submit.prevent="picker.add">
      <label for="path-own-topic" class="mb-2 block text-sm font-medium">{{ t("web.path.topics.own") }}</label>
      <div class="flex flex-wrap gap-2">
        <input id="path-own-topic" :value="typed" type="text" class="field !w-auto min-w-48 flex-1" :maxlength="MAX_TOPIC_CHARS" :placeholder="t('web.path.topics.example')" :disabled="full" autocomplete="off" enterkeyhint="done" @input="picker.type(($event.target as HTMLInputElement).value)" />
        <button type="submit" class="btn-secondary" :disabled="full || !typed.trim()"><Plus class="size-5" aria-hidden="true" />{{ t("web.friends.add") }}</button>
      </div>
    </form>
  </div>
</template>

<script setup lang="ts">
import { MAX_TOPIC_CHARS } from "@polyglot/core/learning-topics";
import { Plus } from "lucide-vue-next";
import { computed } from "vue";
import { createTopicPicker } from "../client/topic-picker";
import { client } from "../vue/client";
import { t } from "../vue/i18n";
import { fieldsOf, useScreen } from "../vue/use-screen";
import ToggleChip from "./ToggleChip.vue";

const { topicName } = client.studyWay;
const myTopics = computed(client.studyWay.topics);
const picker = useScreen(createTopicPicker);
const { typed } = fieldsOf(picker);
const offered = computed(picker.offered);
const full = computed(picker.full);
</script>
