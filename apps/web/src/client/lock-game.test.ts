/**
 * Spec — one visit to "Crack the code":
 *
 * 1. A game is four riddles and a lock with digits in the chosen language; "all mixed" takes the studied languages in turn. A language no
 *    longer studied, or one the game cannot speak, gives way to one it can.
 * 2. The right code opens the lock. A wrong one changes nothing but points at a clue it goes against, until a dial turns.
 * 3. Tries are not limited. A lock counts as clean only when opened at once and without a translation.
 * 4. The learner may ask for the code; the lock then does not count as opened.
 * 5. Clues that were translated or gone against come back at the end, the other sentences of the riddles apart from them. Each
 *    names itself to the server and can be saved, unless it is about digits: those are made up on the device, and only come back
 *    when they were not understood.
 * 6. A reload brings the same lock back with its dials, its clues and what was opened. A broken memory starts afresh.
 * 7. Only a dealt game counts as started, and only its last lock as finished.
 * 8. A game waits for its stories; when they do not come it says so, and trying again brings the same game back.
 * 9. A lock with words cannot be tried before a word is chosen on every dial. Asking for its words is help too.
 * 10. After the game the words of every story are offered once, those of the locks that needed help first. Digits have no words.
 * 11. The device remembers which riddles the learner reached, in any language: none of them comes again while others are left, then those
 *     told longest ago do. A riddle of a game left before it is still new.
 * 12. Opened from the plan it is in the language of the plan, until the learner picks another; a game kept in another one gives way,
 *     and their own choice stays as it was. A language it cannot speak changes nothing.
 */
import { STORIES } from "@polyglot/core/lock-books";
import { ALL_LANGUAGES } from "@polyglot/core/word-snake";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { clientOf, keptIn } from "../../test/client-of";
import { fits, LOCKS_PER_GAME } from "../lib/code-lock/puzzle";
import type { Settings } from "../lib/types";
import type { Client } from "./container";
import { createLockGame, type LockGame, WORDS } from "./lock-game";

const lockLibrary = { read: vi.fn() };
const requests = { send: vi.fn() };
const steps = () => requests.send.mock.calls.map(([, { mode, step }]) => [mode, step]);
let kept: Map<string, string>;
let client: Client;

const visit = (learningLangs: string[] = ["de"], planLang?: string): LockGame => {
  client.settings.change({ learningLangs, nativeLang: "ru" } as Settings);
  return client.open(createLockGame, planLang);
};
async function started(studied?: string[]): Promise<LockGame> {
  const game = visit(studied);
  await game.start();
  return game;
}
const dial = (game: LockGame, code: readonly number[]) => {
  for (const [place, digit] of code.entries()) game.turn(place, digit);
};
function open(game: LockGame): void {
  dial(game, game.lock()?.code ?? []);
  game.tryCode();
}
/** One step off in the first place: it cannot be the code. */
function miss(game: LockGame): void {
  const [first = 0, ...rest] = game.lock()?.code ?? [];
  dial(game, [(first + 1) % (game.lock()?.theme === "numbers" ? 10 : 4), ...rest]);
  game.tryCode();
}

beforeEach(() => {
  vi.resetAllMocks();
  requests.send.mockResolvedValue(undefined);
  lockLibrary.read.mockImplementation(async (lang) => (await import(`@polyglot/core/lock-books/${lang}.json`)).default);
  kept = new Map();
  client = clientOf({ lockLibrary, requests, storage: keptIn(kept) });
});

describe("Crack the code", () => {
  it("plays five locks in the studied language and ends", async () => {
    const game = await started();
    for (let i = 0; i < LOCKS_PER_GAME; i++) {
      expect(game.phase()).toBe("playing");
      expect(game.lock()?.lang).toBe("de");
      open(game);
      expect(game.lock()?.outcome).toBe("opened");
      game.next();
    }
    expect(game.phase()).toBe("done");
    expect(game.clean()).toBe(LOCKS_PER_GAME);
    expect(game.sentences().helped).toEqual([]);
    expect(steps()).toEqual([
      ["lock", "started"],
      ["lock", "finished"],
    ]);
  });

  it("takes the studied languages in turn when all are mixed", async () => {
    const game = visit(["de", "cs"]);
    await game.playIn(ALL_LANGUAGES);
    expect(game.phase()).toBe("intro");
    await game.start();
    const langs = Array.from({ length: LOCKS_PER_GAME }, () => {
      const lang = game.lock()?.lang;
      open(game);
      game.next();
      return lang;
    });
    expect(langs.every((lang, i) => i === 0 || lang !== langs[i - 1])).toBe(true);
  });

  it("gives way to a language it can speak", async () => {
    const game = visit(["de", "cs"]);
    await game.playIn("cs");
    expect(game.language()).toBe("cs");
    expect(visit(["de"]).language()).toBe("de");
    expect(visit(["sk", "de"]).language()).toBe("de");
    expect(visit(["sk"]).language()).toBe("en");
  });

  it("is in the language of the plan it was opened from, and keeps the learner's own choice", async () => {
    const both = ["de", "cs"];
    const own = await started(both);
    expect(own.lock()?.lang).toBe("de");
    const planned = visit(both, "cs");
    await planned.resume();
    expect([planned.phase(), planned.language()]).toEqual(["intro", "cs"]);
    await planned.start();
    expect(planned.lock()?.lang).toBe("cs");
    const code = planned.lock()?.code;

    const again = visit(both, "cs");
    await again.resume();
    expect([again.phase(), again.lock()?.code]).toEqual(["playing", code]);
    expect(visit(both).language()).toBe("de");
    expect(visit(both, "sk").language()).toBe("de");
    await again.playIn("de");
    expect(again.lock()?.lang).toBe("de");
  });

  it("points at a clue the wrong code goes against, until a dial turns", async () => {
    const game = await started();
    miss(game);
    const { clues = [], dials = [], outcome } = game.lock() ?? {};
    expect(outcome).toBeNull();
    const clue = clues[game.get().against ?? -1];
    expect(clue && fits(clue, dials)).toBe(false);
    game.turn(0, 1);
    expect(game.get().against).toBeNull();
    open(game);
    expect(game.lock()?.outcome).toBe("opened");
  });

  it("goes round from nine to zero and back", async () => {
    const game = await started();
    while (game.lock()?.theme !== "numbers") {
      open(game);
      game.next();
    }
    game.turn(1, 10);
    expect(game.lock()?.dials[1]).toBe(0);
    game.turn(1, -1);
    expect(game.lock()?.dials[1]).toBe(9);
  });

  it("does not count a lock opened with help, a second try or the code shown", async () => {
    const game = await started();
    miss(game);
    open(game);
    game.next();
    game.translate(1);
    const translated = game.clues()[1]?.text;
    open(game);
    game.next();
    game.showCode();
    expect(game.lock()).toMatchObject({ outcome: "shown", dials: game.lock()?.code });
    game.next();
    open(game);
    expect(game.clean()).toBe(1);
    expect(game.sentences().helped).toHaveLength(2);
    expect(game.sentences().helped[1]).toMatchObject({ text: translated, lang: "de" });
  });

  it("offers the words of every story after the game, those that needed help apart", async () => {
    const game = await started();
    const helped: string[] = [];
    for (let i = 0; i < LOCKS_PER_GAME; i++) {
      const { theme } = game.lock() ?? {};
      const helps = [() => game.translate(WORDS), () => miss(game), () => game.showCode()];
      if (theme !== "numbers" && theme && helped.length < helps.length) {
        helps[helped.length]?.();
        helped.push(theme);
      }
      open(game);
      game.next();
    }
    // "de-home-2-0": the riddle a word is from.
    const riddles = (words: { id: string }[]) => [...new Set(words.map(({ id }) => id.split("-")[1]))];
    const words = game.words();
    expect(riddles(words.helped)).toEqual(helped);
    expect(riddles(words.clean)).toHaveLength(1);
    expect(new Set([...helped, ...riddles(words.clean)]).size).toBe(4);
    expect(words.helped.every(({ lang, meaning, savable }) => lang === "de" && meaning?.lang === "ru" && savable)).toBe(
      true,
    );
  });

  it("cannot leave a closed lock behind or change an open one", async () => {
    const game = await started();
    game.next();
    expect(game.get().saved.index).toBe(0);
    open(game);
    game.turn(0, 1);
    game.translate(0);
    game.showCode();
    expect(game.lock()).toMatchObject({ outcome: "opened", dials: game.lock()?.code, translated: [] });
  });

  it("comes back to the same lock after a reload, starting nothing anew", async () => {
    const game = await started();
    open(game);
    game.next();
    game.turn(2, 3);
    game.translate(0);
    const again = visit();
    expect(again.phase()).toBe("loading");
    await again.resume();
    expect(again.phase()).toBe("playing");
    expect(again.lock()).toEqual(game.lock());
    expect(again.get().saved.index).toBe(1);
    expect(steps()).toHaveLength(1);
  });

  it("starts afresh from a memory it cannot read", async () => {
    for (const broken of [
      "{",
      "null",
      '{"level":"x","locks":[{"lang":"xx"}],"index":3}',
      '{"locks":7}',
      '{"locks":[{"lang":"de","theme":"x"}]}',
      '{"told":7}',
      '{"told":["x",null]}',
    ]) {
      kept.set("polyglot.lock", broken);
      const game = visit();
      expect(game.phase()).toBe("intro");
      expect(game.get().saved.level).toBe("easy");
      await game.start();
      expect(game.phase()).toBe("playing");
    }
  });

  /** Plays on to the last lock, or to the given number of locks, and names the riddles met. */
  function riddles(game: LockGame, locks = LOCKS_PER_GAME): string[] {
    return Array.from({ length: locks }, (_, i) => {
      if (i > 0) {
        open(game);
        game.next();
      }
      return game.lock()?.theme ?? "";
    }).filter((theme) => theme !== "numbers");
  }

  it("tells every riddle before one comes again, then those told longest ago, after a reload too", async () => {
    const first = riddles(await started());
    const second = riddles(await started(["cs"]));
    const third = riddles(await started());
    expect(new Set([...first, ...second, ...third])).toEqual(new Set(STORIES));
    expect(riddles(await started()).sort()).toEqual(first.sort());
  });

  it("keeps a riddle new when the game was left before it", async () => {
    const met = riddles(await started(), 2);
    const rest = [...riddles(await started()), ...riddles(await started())];
    expect(rest.filter((story) => met.includes(story))).toEqual([]);
  });

  it("deals new locks when the language changes mid-game", async () => {
    const game = await started(["de", "cs"]);
    open(game);
    game.next();
    await game.playIn("cs");
    expect(game.get().saved.index).toBe(0);
    expect(game.lock()?.lang).toBe("cs");
  });

  it("waits for the stories and tries again when they did not come", async () => {
    lockLibrary.read.mockRejectedValueOnce(new Error("offline"));
    const game = await started();
    expect(game.phase()).toBe("failed");
    expect(steps()).toEqual([]);
    await game.retry();
    expect(game.phase()).toBe("playing");
    expect(lockLibrary.read.mock.calls.slice(-2)).toEqual([["de"], ["ru"]]);

    lockLibrary.read.mockRejectedValueOnce(new Error("offline"));
    const again = visit();
    await again.resume();
    expect(again.phase()).toBe("failed");
    await again.retry();
    expect(again.lock()).toEqual(game.lock());
  });

  it("needs a word on every dial, and counts a look at their translation as help", async () => {
    const game = await started();
    if (game.lock()?.theme === "numbers") {
      open(game);
      game.next();
    }
    game.turn(0, 1);
    game.tryCode();
    expect(game.isSet()).toBe(false);
    expect(game.lock()).toMatchObject({ misses: 0, outcome: null });
    game.translate(WORDS);
    const before = game.clean();
    open(game);
    expect(game.lock()?.outcome).toBe("opened");
    expect(game.clean()).toBe(before);
    expect(game.sentences().helped).toEqual([]);
  });

  it("offers every sentence of the riddles to be saved, and of the digits only shows what was not understood", async () => {
    const game = await started();
    let told = 0;
    for (let i = 0; i < LOCKS_PER_GAME; i++) {
      const isDigits = game.lock()?.theme === "numbers";
      if (isDigits) game.translate(0);
      else told += game.clues().length;
      open(game);
      game.next();
    }
    const { helped, rest } = game.sentences();
    expect(helped).toEqual([
      {
        id: "de-digits-0",
        lang: "de",
        text: expect.any(String),
        meaning: expect.anything(),
        savable: false,
        silent: true,
      },
    ]);
    expect(rest).toHaveLength(told);
    expect(new Set(rest.map(({ id }) => id)).size).toBe(told);
    for (const { id, lang, meaning, savable } of rest) {
      expect(id).toMatch(/^de-[a-z]+-\d+$/);
      expect([lang, meaning?.lang, savable]).toEqual(["de", "ru", true]);
    }
  });

  it("saves no sentence in a language the learner does not study", async () => {
    const game = await started(["sk"]);
    expect(game.lock()?.lang).toBe("en");
    expect(game.sentences().rest.some(({ savable }) => savable)).toBe(false);
  });
});
