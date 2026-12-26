import { isApiError } from "../lib/api-error";
import { createStore, type Store } from "./store";
import type { WordSaves } from "./word-saves";

export interface WordAsked {
  text: string;
  lang: string;
  /** The sentence it stands in. */
  context?: string;
}

type Trouble = "tooLong" | "unknown" | "failed";

export interface WordHelpState {
  word: WordAsked | null;
  found: Awaited<ReturnType<WordSaves["lookUp"]>> | null;
  trouble: Trouble | null;
  limit: { resetAt?: string } | null;
  /** Words shown as saved wherever they are met again. */
  kept: ReadonlySet<string>;
}

export interface WordHelp extends Store<WordHelpState> {
  ask: (asked: WordAsked) => Promise<void>;
  save: () => void;
  close: () => void;
}

const keyOf = ({ text, sourceLang }: { text: string; sourceLang: string }) => `${sourceLang} ${text}`;
export const isWordKept = ({ found, kept }: WordHelpState) => found !== null && kept.has(keyOf(found));

function troubleOf(error: unknown): Pick<WordHelpState, "limit" | "trouble"> {
  if (!isApiError(error)) return { limit: null, trouble: "failed" };
  if (error.code === "limit") return { limit: { resetAt: error.body.resetAt }, trouble: null };
  if (error.code === "rejected") return { limit: null, trouble: "tooLong" };
  return { limit: null, trouble: error.code === "unknown_word" ? "unknown" : "failed" };
}

/** One word at a time: what it means, and its place in the dictionary. */
export function createWordHelp({ wordSaves }: { wordSaves: Pick<WordSaves, "lookUp" | "save"> }): WordHelp {
  const { get, set, subscribe } = createStore<WordHelpState>({
    word: null,
    found: null,
    trouble: null,
    limit: null,
    kept: new Set(),
  });

  function mark(key: string, saved: boolean): void {
    const kept = new Set(get().kept);
    if (saved) kept.add(key);
    else kept.delete(key);
    set({ kept });
  }

  return {
    get,
    subscribe,
    async ask(asked) {
      set({ word: asked, found: null, trouble: null, limit: null });
      try {
        const found = await wordSaves.lookUp(asked.text, asked.lang, asked.context);
        if (get().word !== asked) return;
        if (found.saved) mark(keyOf(found), true);
        set({ found });
      } catch (error) {
        if (get().word === asked) set(troubleOf(error));
      }
    },
    save() {
      const { word, found } = get();
      if (!word || !found || isWordKept(get())) return;
      const { text, sourceLang, translation } = found;
      const { context } = word;
      mark(keyOf(found), true);
      // A refused one is named in a message: the card may be long closed.
      wordSaves.save([{ text, sourceLang, translation, ...(context ? { context } : {}) }], () =>
        mark(keyOf(found), false),
      );
    },
    close: () => set({ word: null }),
  };
}
