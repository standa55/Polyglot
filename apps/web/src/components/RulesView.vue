<template>
  <section class="space-y-6">
    <template v-if="!isRun">
      <BackLink v-if="topic && !fromOutside" inside href="/learn/rules/" :label="t('web.learn.hub.rules.title')" @click="go($event, {})" />
      <BackLink v-else href="/learn/" :label="t('web.nav.learn')" />
      <h1 class="page-title">{{ topic?.title ?? t("web.learn.hub.rules.title") }}</h1>
    </template>
    <h1 v-else class="sr-only">{{ t("web.learn.hub.rules.title") }}</h1>

    <div v-if="failed" class="card space-y-4">
      <p role="alert" class="rounded-2xl bg-danger-soft px-4 py-3 text-sm text-danger">{{ t("web.common.error") }}</p>
      <button type="button" class="btn-primary" @click="load">{{ t("web.common.retry") }}</button>
    </div>
    <MonsterLoader v-else-if="loading" :label="t('web.common.loading')" />

    <LevelTest v-else-if="testing" :lang="testing" @done="levelFound" @close="testing = null" />

    <StudyRun v-else-if="source" :key="state.run" :source="source" :lang="languageOfRun(state)" @close="open({})" @more="more" />

    <article v-else-if="topic" class="card space-y-6">
      <StudyRule :rule="topic" :lang="topic.topicId.slice(0, 2)">
        <ul v-if="topic.extra.length || topic.reasons.length" class="list-disc space-y-2 pl-5 text-base">
          <li v-for="line in [...topic.extra, ...topic.reasons]" :key="line">{{ line }}</li>
        </ul>
      </StudyRule>
      <a v-if="topic.lessonIds[0]" :href="address({ lesson: lessonOfTopic(state) })" class="btn-primary" @click="go($event, { lesson: lessonOfTopic(state) })">{{ t("web.rules.openLesson") }}</a>
    </article>

    <template v-else-if="home">
      <div v-if="home.languages.length > 1" class="flex flex-wrap gap-2">
        <ToggleChip v-for="code in home.languages" :key="code" :pressed="code === home.lang" @click="chooseLang(code)"><LangFlag :code="code" />{{ languageName(code) }}</ToggleChip>
      </div>
      <p v-if="!home.lang" class="text-xl">{{ t("web.rules.none") }}</p>
      <template v-else>
        <article v-if="found" class="card space-y-2">
          <h2 ref="foundHeading" tabindex="-1" class="text-2xl font-semibold outline-none">{{ found.title }}</h2>
          <p class="text-base">{{ found.text }}</p>
        </article>
        <article v-if="home.next" class="card space-y-4">
          <div class="space-y-1">
            <h2 class="text-2xl font-semibold">{{ home.next.title }}</h2>
            <p class="text-base text-ink-muted">{{ home.next.about }}</p>
            <p v-if="home.next.harder" class="text-base text-ink-muted">{{ t("web.rules.harder") }}</p>
          </div>
          <div class="flex flex-wrap gap-3">
            <a :href="address({ lesson: home.next.lessonId })" class="btn-primary" @click="go($event, { lesson: home.next.lessonId })">{{ t(home.next.part ? "web.rules.goOn" : "web.rules.begin") }}</a>
            <button v-if="home.offersLevelTest && home.lang" type="button" class="btn-secondary" @click="testing = home.lang">{{ t("web.path.level.title") }}</button>
          </div>
        </article>
        <p v-else class="text-xl">{{ t("web.rules.allDone") }}</p>

        <section v-if="home.returns?.length" class="card space-y-2">
          <h2 class="text-2xl font-semibold">{{ t("web.rules.returns") }}</h2>
          <a v-for="item in home.returns" :key="item.topicId" :href="address({ back: item.topicId })" class="state-layer -mx-2 flex min-h-12 items-center gap-3 rounded-xl px-2 text-base font-medium" @click="go($event, { back: item.topicId })">
            <span class="min-w-0 flex-1 py-2">{{ item.title }}</span><ChevronRight class="size-5 shrink-0 text-ink-muted" aria-hidden="true" />
          </a>
        </section>

        <div class="card">
          <CardFold plain :label="t('web.rules.all')">
            <section v-for="{ group, topics } in topicGroups(state)" :key="group" class="mt-4 first:mt-0">
              <h3 class="text-xl font-semibold">{{ t(`web.rules.group.${group}`) }}</h3>
              <a v-for="item in topics" :key="item.id" :href="address({ topic: item.id })" class="state-layer -mx-2 flex min-h-12 items-center gap-3 rounded-xl px-2 py-2" @click="go($event, { topic: item.id })">
                <span class="min-w-0 flex-1">
                  <span class="block text-base font-medium">{{ item.title }}</span>
                  <span class="block text-sm text-ink-muted" :lang="home.lang">{{ item.form }}</span>
                </span>
                <span v-if="item.progress !== 'new'" :class="['inline-flex shrink-0 items-center gap-1 text-sm font-medium', item.progress === 'begun' ? 'text-hue-yellow' : 'text-hue-green']"><Check v-if="item.progress !== 'begun'" class="size-4" aria-hidden="true" />{{ t(`web.rules.progress.${item.progress}`) }}</span>
                <ChevronRight class="size-5 shrink-0 text-ink-muted" aria-hidden="true" />
              </a>
            </section>
          </CardFold>
        </div>
      </template>
    </template>
  </section>
</template>

<script setup lang="ts">
import { Check, ChevronRight } from "lucide-vue-next";
import { computed, nextTick, onMounted, onUnmounted, ref } from "vue";
import type { LevelTestState } from "../client/level-test";
import { createRules, languageOfRun, lessonOfTopic, type RulesPlace, topicGroups } from "../client/rules";
import { cameFrom, openAddress } from "../dom/came-from";
import { planLangIn } from "../lib/path-stage";
import { t } from "../vue/i18n";
import { isPlainClick } from "../lib/navigation";
import type { LevelSummary } from "../lib/types";
import { languageName } from "../vue/settings";
import { fieldsOf, useScreen } from "../vue/use-screen";
import { useStore } from "../vue/use-store";
import BackLink from "./BackLink.vue";
import CardFold from "./CardFold.vue";
import LangFlag from "./LangFlag.vue";
import LevelTest from "./LevelTest.vue";
import MonsterLoader from "./MonsterLoader.vue";
import StudyRule from "./StudyRule.vue";
import StudyRun from "./StudyRun.vue";
import ToggleChip from "./ToggleChip.vue";

const rules = useScreen(createRules, { lang: planLangIn(window.location.search), onGo: open });
const { load, more, chooseLang } = rules;
const state = useStore(rules);
const { home, topic, source, loading, failed, place } = fieldsOf(rules);
/** The language whose level is being tested: the topics are then picked by what it finds. */
const testing = ref<string | null>(null);
const found = ref<LevelSummary | null>(null);
const foundHeading = ref<HTMLElement | null>(null);
/** Opened from another page: back leads there, not to the list the learner has not seen. */
const fromOutside = ref(false);
const isRun = computed(() => Boolean(place.value.lesson ?? place.value.back));

function address(to: RulesPlace): string {
  const query = new URLSearchParams(Object.entries(to).filter(([, id]) => id)).toString();
  return `/learn/rules/${query && `?${query}`}`;
}
function readPlace(): void {
  const query = new URLSearchParams(window.location.search);
  fromOutside.value = cameFrom()?.steps === 1;
  rules.open({ lesson: query.get("lesson") ?? undefined, back: query.get("back") ?? undefined, topic: query.get("topic") ?? undefined });
}
async function levelFound(step: NonNullable<LevelTestState["outcome"]>): Promise<void> {
  found.value = step.status === "done" ? step : null;
  testing.value = null;
  window.scrollTo({ top: 0 });
  await load();
  await nextTick();
  foundHeading.value?.focus({ preventScroll: true });
}
function open(to: RulesPlace): void {
  found.value = null;
  openAddress(address(to));
  readPlace();
  window.scrollTo({ top: 0 });
}
function go(event: MouseEvent, to: RulesPlace): void {
  if (!isPlainClick(event)) return;
  event.preventDefault();
  open(to);
}

function onPopState(): void {
  if (window.location.pathname === "/learn/rules/") readPlace();
}
onMounted(() => {
  window.addEventListener("popstate", onPopState);
  readPlace();
});
onUnmounted(() => window.removeEventListener("popstate", onPopState));
</script>
