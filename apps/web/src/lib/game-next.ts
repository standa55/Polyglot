import { ALL_LANGUAGES } from "@polyglot/core/word-snake";
import { type GamePage, games, has, inPlanLang, type LearnFeatures, type LearnMode } from "./learn-modes";

/** The two games that deal words missed in another. */
export type MissedWordsGame = "snake" | "feed";

/** The one thing offered beside "Play again" when a game is over. */
export type GameNext =
  | { kind: "plan"; href: string }
  | { kind: "words"; href: string; mode: LearnMode; to: MissedWordsGame }
  | { kind: "other"; href: string; mode: LearnMode };

export interface FinishedGame {
  game: GamePage;
  /** What it was played in: a studied language, or `ALL_LANGUAGES`. */
  language: string;
  /** Opened as a part of the day's plan. */
  fromPlan: boolean;
  /** The language of the plan that led here once its day was done: the next game stays in it. */
  planLang?: string;
  /** Whether there are missed words that the game of `WORDS_MEET_IN` can deal. */
  missed: boolean;
  features: LearnFeatures;
  /** Finished on this device, the latest last. */
  finished: readonly GamePage[];
}

const PLAN = "/path/";

/** Another way to meet the same word: letters after a picture, a choice after spelling or describing. */
const WORDS_MEET_IN: Partial<Record<GamePage, MissedWordsGame>> = { snake: "feed", feed: "snake", explain: "feed" };

export function gameNext(ended: FinishedGame): GameNext | null {
  const { game, language, fromPlan, planLang, missed, features, finished } = ended;
  if (fromPlan) return { kind: "plan", href: PLAN };
  const open = games(features).filter(({ page }) => page !== game && features.access(page) === "ok");
  const to = WORDS_MEET_IN[game];
  const forWords = missed && open.find(({ page }) => page === to);
  if (to && forWords) return { kind: "words", href: forWords.href, mode: forWords, to };
  // Another language picked in the game is the learner's own choice: the plan's no longer holds.
  const kept = planLang === language ? planLang : undefined;
  const turn = ({ page }: LearnMode) => finished.findIndex((played) => played === page);
  const [other] = open
    .filter((mode) => language === ALL_LANGUAGES || has(mode, language))
    .sort((a, b) => turn(a) - turn(b));
  return other ? { kind: "other", href: kept ? inPlanLang(other, kept) : other.href, mode: other } : null;
}
