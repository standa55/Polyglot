import { pressed } from "../lib/scene-game";
import type { PathSkill, Phrase, SceneLine, ScenePlayed, SceneTurn } from "../lib/types";
import type { Api } from "./api";
import type { Language } from "./language";
import { type MentorLimit, mentorRefusal } from "./mentor-refusal";
import type { Offers } from "./offers";
import type { DeviceStorage, Haptics } from "./ports";
import { createSaves, type Saves } from "./saves";
import { createStore, type Store } from "./store";

interface Played {
  lines: SceneLine[];
  aims: (string | null)[];
  hints: Phrase[];
  words: Phrase[];
  /** What the other person knows; null: there is no riddle, or the scene was begun before there was one. */
  secret: number | null;
  /** What is marked on the board. */
  marks: readonly number[];
}
interface Kept extends Omit<Played, "secret" | "marks"> {
  secret?: number | null;
  marks?: readonly number[];
  of: string;
  /** Done, and the page has not been told: the last answer came after the learner had left. */
  untold: boolean;
}

export interface PathSceneState extends Played {
  busy: boolean;
  limit: MentorLimit | null;
  errorText: string | null;
  answer: string;
}

export interface PathScene extends Store<PathSceneState> {
  saves: Saves;
  /** Told of a scene that was finished without the learner. */
  tell: () => void;
  stop: () => void;
  /** The other person speaks first. What was played before stays if they do not. */
  begin: () => Promise<boolean>;
  write: (answer: string) => void;
  /** The line shows at once; false: it did not get through and is taken back into the box. */
  say: () => Promise<boolean>;
  /** Something on the board of a riddle is pressed. */
  press: (index: number) => void;
  /** The learner acts on the riddle instead of speaking. */
  give: (answer: number) => Promise<boolean>;
  saveWord: (word: string) => void;
}

// One scene is kept, the last one played: enough for a reload or a look at another page.
const KEY = "web.path.scene";
/** What the server takes; the earliest lines drop out of a scene that runs longer. */
const MAX_LINES = 40;

/** With a riddle the last aim ends it: once it is solved, there is nothing left to ask. */
export const isSceneDone = ({ aims, secret }: Pick<PathSceneState, "aims" | "secret">) =>
  secret === null ? aims.every((aim) => aim !== null) : aims.at(-1) !== null;
/** Every answer given to a riddle and still not over: each was wrong. */
export const triedAnswers = (state: Pick<PathSceneState, "aims" | "secret" | "lines">) =>
  isSceneDone(state) ? [] : state.lines.flatMap(({ answer }) => answer ?? []);
/** The learner's lines with the mistake put right, to be read whole. */
export const mendedLines = ({ lines }: Pick<PathSceneState, "lines">) =>
  lines.flatMap(({ content, better }) => {
    const at = better ? content.indexOf(better.said) : -1;
    return better && at >= 0
      ? [{ before: content.slice(0, at), say: better.say, after: content.slice(at + better.said.length) }]
      : [];
  });
const spoken = (lines: readonly SceneLine[]) => lines.filter(({ answer }) => answer === undefined).slice(-MAX_LINES);

/** Another one than before: played again, the scene asks for other words. */
function pick(count: number, but: number | null): number {
  const others = Array.from({ length: count }, (_, index) => index).filter((index) => index !== but);
  return others[Math.floor(Math.random() * others.length)] ?? 0;
}
export const isSceneBegun = (state: PathSceneState) => state.lines.length > 0 || (state.busy && !isSceneDone(state));

/** A skill played as a scene. `onDone`: all three aims are done, told once for every time it is played, on the next visit if the learner has left by then. */
export function createPathScene(
  ports: {
    api: Pick<Api, "pathScene" | "savePathWord">;
    haptics: Haptics;
    language: Pick<Language, "t">;
    offers: Pick<Offers, "show">;
    storage: DeviceStorage;
  },
  { lang, skill, onDone }: { lang: string; skill: PathSkill; onDone: (played: ScenePlayed) => void },
): PathScene {
  const { api, haptics, language, offers, storage } = ports;
  const of = `${lang}/${skill.id}`;
  const secrets = skill.game?.secrets ?? 0;
  const fresh = (but: number | null = null): Played => ({
    lines: [],
    aims: skill.aims.map(() => null),
    hints: [],
    words: [],
    secret: secrets > 0 ? pick(secrets, but) : null,
    marks: [],
  });

  function kept(): Kept | null {
    try {
      const stored = JSON.parse(storage.get(KEY) ?? "null") as Kept | null;
      return stored?.of === of ? stored : null;
    } catch {
      return null;
    }
  }
  const before = kept();
  const { get, set, subscribe } = createStore<PathSceneState>({
    ...fresh(),
    ...(before && {
      lines: before.lines,
      aims: before.aims,
      hints: before.hints,
      words: before.words,
      secret: before.secret ?? null,
      marks: before.marks ?? [],
    }),
    busy: false,
    limit: null,
    errorText: null,
    answer: "",
  });
  const saves = createSaves({}, { atOnce: true });
  let untold = before?.untold ?? false;
  let gone = false;

  const played = (): Played => {
    const { lines, aims, hints, words, secret, marks } = get();
    return { lines, aims, hints, words, secret, marks };
  };
  function keep(): void {
    const now: Kept = { of, ...played(), untold };
    storage.set(KEY, JSON.stringify(now));
  }

  function tell(): void {
    if (!untold || gone) return;
    untold = false;
    keep();
    const { aims, lines } = get();
    onDone({
      said: aims.map((aim) => aim ?? ""),
      better: lines.flatMap(({ better }) => better ?? []),
      lines: spoken(lines),
    });
  }

  function take(turn: SceneTurn): void {
    const { lines, aims, words } = get();
    // An aim once done stays done: the model reads the scene anew each time and may change its mind.
    const got = turn.aims.flatMap((aim, index) => (aim !== null && aims[index] === null ? [index] : []));
    const known = new Set(words.map(({ text }) => text));
    set({
      aims: aims.map((aim, index) => aim ?? turn.aims[index] ?? null),
      lines: [
        ...lines.map((line, index) =>
          index === lines.length - 1 && line.role === "user" ? { ...line, better: turn.better, got } : line,
        ),
        { role: "assistant", content: turn.reply, meaning: turn.meaning },
      ],
      hints: turn.hints,
      words: [...words, ...turn.words.filter(({ text }) => !known.has(text))],
    });
    keep();
  }

  async function ask(failed: string, given?: number): Promise<boolean> {
    set({ busy: true, limit: null, errorText: null });
    const wasDone = isSceneDone(get());
    try {
      const { lines, aims, secret } = get();
      const said = spoken(lines).map(({ role, content }) => ({ role, content }));
      const riddle = secret !== null && { secret, answer: given };
      take(
        await api.pathScene({ lang, skill: skill.id, lines: said, done: aims.map((aim) => aim !== null), ...riddle }),
      );
      haptics.play("success");
      if (!wasDone && isSceneDone(get())) {
        untold = true;
        keep();
      }
      tell();
      return true;
    } catch (error) {
      haptics.play("error");
      const refusal = mentorRefusal(language.t, error, failed);
      if (refusal.locked) offers.show(refusal.locked);
      set({ limit: refusal.limit, errorText: refusal.text });
      return false;
    } finally {
      set({ busy: false });
    }
  }

  return {
    get,
    subscribe,
    saves,
    tell,
    stop: () => {
      gone = true;
    },
    async begin() {
      const earlier = played();
      // The one dealt when the page opened has not been played yet.
      const dealt = earlier.secret !== null && earlier.lines.length === 0;
      set({ ...fresh(earlier.secret), ...(dealt && { secret: earlier.secret }), answer: "" });
      if (await ask("web.common.error")) return true;
      set(earlier);
      return false;
    },
    write: (answer) => set({ answer }),
    async say() {
      const { answer, busy, lines } = get();
      const content = answer.trim();
      if (!content || busy) return false;
      set({ answer: "" });
      haptics.play("tap");
      set({ lines: [...lines, { role: "user", content }] });
      if (await ask("web.path.scene.error")) return true;
      set({ lines, answer: get().answer || answer });
      return false;
    },
    press(index) {
      if (!skill.game) return;
      haptics.play("tap");
      set({ marks: pressed(skill.game, get().marks, index) });
      keep();
    },
    async give(given) {
      const { busy, lines } = get();
      if (busy) return false;
      set({ lines: [...lines, { role: "user", content: "", answer: given }] });
      if (await ask("web.path.scene.error", given)) return true;
      set({ lines });
      return false;
    },
    saveWord: (word) => void saves.save(word, () => api.savePathWord(lang, word)),
  };
}
