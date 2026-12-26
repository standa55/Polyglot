import { cleanTopic, LEARNING_TOPIC_IDS, MAX_LEARNING_TOPICS } from "@polyglot/core/learning-topics";
import { createStore, type Store } from "./store";
import type { StudyWay } from "./study-way";

export interface TopicPickerState {
  typed: string;
  /** Kept in view when switched off, so a slip of the finger does not cost the words typed. */
  written: readonly string[];
}

export interface TopicPicker extends Store<TopicPickerState> {
  offered: () => string[];
  /** As many are chosen as may be. */
  full: () => boolean;
  toggle: (topic: string) => void;
  type: (text: string) => void;
  /** The topic typed. */
  add: () => void;
  /** Words typed and not added were meant to be, whichever way the learner leaves: a button, Escape or a pull down. */
  stop: () => void;
}

/** What the learner wants to get better at. */
export function createTopicPicker({
  studyWay,
}: {
  studyWay: Pick<StudyWay, "chooseTopics" | "topicName" | "topics">;
}): TopicPicker {
  const { chooseTopics, topicName, topics } = studyWay;
  const { get, set, subscribe } = createStore<TopicPickerState>({ typed: "", written: [] });
  const offered = () => [...new Set<string>([...LEARNING_TOPIC_IDS, ...get().written, ...topics()])];
  const full = () => topics().length >= MAX_LEARNING_TOPICS;

  function add(): void {
    const topic = cleanTopic(get().typed);
    set({ typed: "" });
    if (!topic || full()) return;
    const same = (name: string) => name.toLowerCase() === topic.toLowerCase();
    // Typed by the name of one already offered: that one is meant.
    const known = offered().find((item) => same(item) || same(topicName(item)));
    if (known && topics().includes(known)) return;
    void chooseTopics([...topics(), known ?? topic]);
  }

  return {
    get,
    subscribe,
    offered,
    full,
    toggle(topic) {
      const on = topics().includes(topic);
      if (on) set({ written: [...get().written, topic] });
      void chooseTopics(on ? topics().filter((item) => item !== topic) : [...topics(), topic]);
    },
    type: (typed) => set({ typed }),
    add,
    stop: add,
  };
}
