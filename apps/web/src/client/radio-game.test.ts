/**
 * Spec — "Wave" (what the screen shows is pinned in `test/screens/radio.test.ts`):
 *
 * 1. The sound is opened inside the tap. A voice is caught by the learner's own word, never by the knob alone.
 * 2. Another voice taken for the wanted one is marked, said to be the wrong one, and cannot be taken again; its phrase
 *    is to be heard again.
 * 3. The knob passing to another voice plays that one; between two voices there is only the noise.
 * 4. A phrase counts as known only at the first try and without the answer, and it is kept at once.
 * 5. A recording that did not come makes this wave a silent one; the next is tried with sound again.
 * 6. A hidden page is quiet, and everything ends with the screen.
 * 7. The phrase of a wave is saved whole, by its id; one the dictionary has is known from the start, and after the game both are.
 */
import type { RunPhrase } from "@polyglot/core/run-phrases";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { clientOf, keptIn } from "../../test/client-of";
import type { Tile } from "../lib/radio/radio";
import type { Settings } from "../lib/types";
import { createRadioGame } from "./radio-game";
import { loadRadio } from "./radio-store";

const PHRASES = ["bread", "milk", "rice", "soup", "fish", "salt", "corn", "meat", "eggs", "peas"].map((word) => ({
  id: word,
  level: "A1",
  topic: "sentence",
  parts: ["We eat ", [word, "sand"], " at home."],
  hints: { en: `the ${word} one` },
})) as unknown as readonly RunPhrase[];

function visit(heard = async () => true, learnApi = {}) {
  const storage = keptIn(new Map());
  const sound = {
    prepare: vi.fn(),
    seek: vi.fn(heard),
    lock: vi.fn(),
    say: vi.fn(heard),
    saySlowly: vi.fn(heard),
    near: vi.fn(),
    hush: vi.fn(),
    wake: vi.fn(),
    rest: vi.fn(),
    close: vi.fn(),
  };
  let show: (here: boolean) => void = () => undefined;
  const open = vi.fn(() => sound);
  const client = clientOf({
    storage,
    learnApi: { savedGamePhrases: async () => ({ ids: [] }), ...learnApi },
    radios: { open },
    gameBooks: { phrases: async () => PHRASES },
    presence: {
      here: () => true,
      follow: (listener: typeof show) => {
        show = listener;
        return () => undefined;
      },
      onReturn: () => () => undefined,
    },
    requests: { send: async () => null },
  });
  client.settings.change({ learningLangs: ["en"], nativeLang: "en" } as Settings);
  const game = client.open(createRadioGame);
  game.pickLevel("A1");
  return { game, open, sound, storage, show: (here: boolean) => show(here) };
}
type Game = ReturnType<typeof visit>["game"];

const waveOf = (game: Game) => {
  const wave = game.wave();
  if (!wave) throw new Error("nothing is on the air");
  return wave;
};
function catchWave(game: Game) {
  game.tune(waveOf(game).at);
  game.intercept();
}
function lureOf(game: Game) {
  const { phrase, voices } = waveOf(game);
  const lure = voices.find((voice) => voice.phrase !== phrase);
  if (!lure) throw new Error("the wanted voice is alone on the air");
  return lure;
}
function rightTiles(game: Game): Tile[] {
  const { tiles, words } = waveOf(game);
  const left = [...tiles];
  return words.map(
    (word) =>
      left.splice(
        left.findIndex((tile) => tile.text === word && !tile.decoy),
        1,
      )[0] as Tile,
  );
}

beforeEach(() => void vi.useFakeTimers());
afterEach(() => void vi.useRealTimers());

describe("a game of waves", () => {
  it("saves the phrase of a wave whole, and knows what the dictionary has", async () => {
    const savedGamePhrases = vi.fn(async (_: string, ids: string[]) => ({ ids: ids.slice(1, 2) }));
    const saveGamePhrase = vi.fn(async () => ({ entryId: 1 }));
    const { game } = visit(undefined, { savedGamePhrases, saveGamePhrase });
    expect(game.phrase()).toBeNull();
    await game.begin();
    const ids = game.get().waves.map(({ phrase }) => phrase.id);
    expect(savedGamePhrases).toHaveBeenCalledExactlyOnceWith("radio", ids);
    const phrase = game.phrase();
    expect(phrase).toMatchObject({ id: ids[0], text: `We eat ${ids[0]} at home.`, savable: true });
    await vi.advanceTimersByTimeAsync(0);
    await game.phrases.save(phrase?.id ?? "");
    expect(saveGamePhrase).toHaveBeenCalledExactlyOnceWith("radio", ids[0]);
    expect([...game.phrases.get().saved].sort()).toEqual(ids.slice(0, 2).sort());
  });

  it("opens the sound inside the tap and catches a voice only when told to", async () => {
    const { game, open, sound } = visit();
    const begun = game.begin();
    expect(open).toHaveBeenCalledOnce();
    await begun;
    const { at, voices } = waveOf(game);
    expect(sound.prepare).toHaveBeenCalledWith(voices.map(({ phrase }) => phrase.id));
    game.tune(at);
    await vi.advanceTimersByTimeAsync(2000);
    expect(game.get().stage).toBe("seek");
    game.tune(at + 0.2);
    game.intercept();
    expect(game.get()).toMatchObject({ stage: "build", at });
    expect(sound.lock).toHaveBeenCalledOnce();
  });

  it("marks a voice taken for the wanted one, and has its phrase heard again", async () => {
    const { game, sound, storage } = visit();
    await game.begin();
    const { at, phrase } = lureOf(game);
    game.tune(at);
    expect(game.canIntercept()).toBe(true);
    game.intercept();
    expect(game.get().stage).toBe("seek");
    expect(sound.lock).not.toHaveBeenCalled();
    expect(game.canIntercept()).toBe(false);
    expect(game.status()).toContain("wrong");
    expect(game.readout()?.text).toBe(phrase.hints.en);
    expect(game.spots()).toEqual([{ at, wrong: true }]);
    expect(loadRadio(storage).known[phrase.id]?.good).toBe(0);
    expect(game.missed().map(({ id }) => id)).toEqual([phrase.id]);
    catchWave(game);
    expect(game.get().stage).toBe("build");
  });

  it("plays the voice the knob came to, and only the noise between two", async () => {
    const { game, sound } = visit();
    await game.begin();
    const [first, second] = waveOf(game).voices;
    if (!first || !second) throw new Error("too few voices");
    game.tune(first.at);
    expect(sound.seek).toHaveBeenLastCalledWith(first.phrase.id);
    const asked = sound.seek.mock.calls.length;
    game.tune(first.at + 0.1);
    expect(sound.seek).toHaveBeenCalledTimes(asked);
    game.tune(first.at + 2);
    expect(sound.seek).toHaveBeenLastCalledWith(undefined);
    game.tune(second.at);
    expect(sound.seek).toHaveBeenLastCalledWith(second.phrase.id);
  });

  it("knows a phrase only at the first try and without the answer, and keeps it at once", async () => {
    const { game, storage } = visit();
    await game.begin();
    catchWave(game);
    const first = waveOf(game).phrase.id;
    game.place(rightTiles(game));
    game.check();
    expect(game.get().stage).toBe("caught");
    expect(loadRadio(storage).known[first]?.good).toBe(1);
    game.next();
    catchWave(game);
    const second = waveOf(game).phrase.id;
    game.place(rightTiles(game).slice(0, 1));
    game.check();
    expect(game.message()).not.toBe("");
    game.place(rightTiles(game));
    game.check();
    expect(loadRadio(storage).known[second]?.good).toBe(0);
    game.next();
    catchWave(game);
    const third = waveOf(game).phrase.id;
    game.giveUp();
    expect(game.get().shown).toBe(true);
    expect(loadRadio(storage).known[third]?.good).toBe(0);
    expect(game.right().map(({ id }) => id)).toEqual([first]);
    expect(game.missed().map(({ id }) => id)).toEqual(expect.arrayContaining([second, third]));
  });

  it("plays a wave whose recording did not come in silence, and tries the next one with sound", async () => {
    let comes = false;
    const { game, sound } = visit(async () => comes);
    await game.begin();
    await vi.advanceTimersByTimeAsync(0);
    expect(game.mute()).toBe(true);
    expect(sound.hush).toHaveBeenCalled();
    catchWave(game);
    game.giveUp();
    comes = true;
    game.next();
    await vi.advanceTimersByTimeAsync(0);
    expect(game.mute()).toBe(false);
  });

  it("is quiet in a hidden page, and ends with the screen", async () => {
    const { game, sound, show } = visit();
    await game.begin();
    show(false);
    expect(sound.rest).toHaveBeenCalled();
    show(true);
    expect(sound.wake).toHaveBeenCalled();
    game.tune(waveOf(game).at);
    game.stop();
    await vi.advanceTimersByTimeAsync(2000);
    expect(sound.close).toHaveBeenCalled();
    expect(game.get().stage).toBe("seek");
  });
});
