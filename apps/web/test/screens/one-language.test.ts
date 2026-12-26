/**
 * Spec — what is opened from the plan is in the language of the plan (`?lang=`): every page that has a language to choose
 * begins in it, and what was kept in another one gives way; the learner's own choice stays as it was.
 */
import { expect, it } from "vitest";
import { fixtures } from "../../scripts/visual-audit/fixtures.mjs";
import { type Answers, expectStory, openScreen } from "./screen";

const plain = fixtures(false, "en");
const both = {
  "GET /me": { ...plain["GET /me"], learnsByPath: true },
  "GET /settings": { ...plain["GET /settings"], learningLangs: ["de", "en"] },
};
const open = (page: string, search: string, { answers = {}, kept = {} }: { answers?: Answers; kept?: object } = {}) =>
  openScreen(page, `/learn/${page}/${search}`, { answers: { ...both, ...answers }, kept: { ...kept } });

it.each(["feed", "snake", "explain", "lock", "lesson", "rules", "expressions"])("%s", async (page) => {
  const screen = await open(page, "?lang=en", {
    answers: { "GET /rules": { ...plain["GET /rules"], languages: ["de", "en"] } },
  });
  for (const start of ["web.feed.start", "web.lesson.start"]) if (screen.has(start)) await screen.press(start);
  expectStory(screen);
});

it("the learner's own choice comes back without the plan", async () => {
  for (const [page, key] of [
    ["snake", "polyglot.snake"],
    ["explain", "polyglot.explain"],
    ["lock", "polyglot.lock"],
  ] as const) {
    const own = await open(page, "");
    if (own.has("web.feed.start")) await own.press("web.feed.start");
    if (page === "explain") await own.press("web.games.reveal");
    const kept = { [key]: localStorage.getItem(key) ?? "" };
    const planned = await open(page, "?lang=en", { kept });
    expectStory(planned);
    expect(localStorage.getItem(key)).toMatchSnapshot("kept");
  }
});

it("words begin in the language of the plan they were opened from, or of the one followed", async () => {
  const kept = { "web.path.lang": "en" };
  const free = { "GET /me": { ...both["GET /me"], learnsByPath: false } };
  for (const [search, answers] of [
    ["?lang=de", {}],
    ["?lang=ja", {}],
    ["", {}],
    ["", free],
  ] as [string, Answers][]) {
    const screen = await open("pick", search, { answers, kept });
    if (screen.has("web.learn.pick.otherTopics")) await screen.press("web.learn.pick.otherTopics");
    await screen.act("the last topic", () =>
      ([...document.querySelectorAll("main li > button.card")].at(-1) as HTMLElement).click(),
    );
    expectStory(screen);
  }
});
