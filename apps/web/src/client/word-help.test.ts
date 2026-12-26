/**
 * Spec — the card of help with a word:
 *
 * 1. It shows the word at once and its translation when it comes; a later word is not overwritten by an earlier answer.
 * 2. It saves with the sentence, is shown as saved at once, once, and is taken back when the server refuses.
 * 3. A word the dictionary has is shown as saved.
 * 4. A reached limit, a selection that is no word and a lost connection are told apart.
 */
import { beforeEach, describe, expect, it, vi } from "vitest";
import { ApiError } from "../lib/api-error";
import { createWordHelp, isWordKept } from "./word-help";

const server = { lookUp: vi.fn(), save: vi.fn() };
const open = () => createWordHelp({ wordSaves: server });

let n = 0;
const answer = (text: string, more = {}) => ({
  text,
  sourceLang: "en",
  translation: `(${text})`,
  saved: false,
  canSave: true,
  ...more,
});
const word = () => ({ text: `word${++n}`, lang: "en", context: "The sentence." });

beforeEach(() => {
  server.lookUp.mockReset().mockImplementation(async (text: string) => answer(text));
  server.save.mockReset();
});

describe("help with a word", () => {
  it("answers for the last word asked", async () => {
    const help = open();
    const [first, second] = [word(), word()];
    let late = (_: unknown) => {};
    server.lookUp.mockImplementationOnce(() => new Promise((resolve) => (late = resolve)));
    const slow = help.ask(first);
    expect(help.get().word).toBe(first);
    expect(help.get().found).toBeNull();
    await help.ask(second);
    late(answer(first.text));
    await slow;
    expect(help.get().found?.text).toBe(second.text);
  });

  it("saves once with the sentence, and takes a refused one back", async () => {
    const help = open();
    const asked = word();
    await help.ask(asked);
    help.save();
    help.save();
    expect(isWordKept(help.get())).toBe(true);
    expect(server.save).toHaveBeenCalledOnce();
    const [words, refuse] = server.save.mock.calls[0] ?? [];
    expect(words).toEqual([
      { text: asked.text, sourceLang: "en", translation: `(${asked.text})`, context: "The sentence." },
    ]);
    refuse();
    expect(isWordKept(help.get())).toBe(false);
  });

  it("knows a word that is in the dictionary", async () => {
    const help = open();
    const asked = word();
    server.lookUp.mockResolvedValueOnce(answer(asked.text, { saved: true }));
    await help.ask(asked);
    expect(isWordKept(help.get())).toBe(true);
  });

  it.each([
    [new ApiError(422, { code: "rejected" }), "tooLong", null],
    [new ApiError(422, { code: "unknown_word" }), "unknown", null],
    [new TypeError("offline"), "failed", null],
    [new ApiError(429, { code: "limit", resetAt: "2027-01-01T00:00:00Z" }), null, { resetAt: "2027-01-01T00:00:00Z" }],
  ])("tells what went wrong: %s", async (error, trouble, limit) => {
    const help = open();
    server.lookUp.mockRejectedValueOnce(error);
    await help.ask(word());
    expect([help.get().trouble, help.get().limit]).toEqual([trouble, limit]);
  });
});
