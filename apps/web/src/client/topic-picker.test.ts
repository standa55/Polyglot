/**
 * Spec — choosing topics:
 * 1. A tap switches a topic on or off. One the learner wrote stays in view when switched off.
 * 2. A written topic is chosen; written by the name of an offered one, that one is meant, and one already chosen is not chosen twice.
 * 3. With as many as may be, no more are taken.
 * 4. Leaving takes what was typed and not added.
 */
import { MAX_LEARNING_TOPICS } from "@polyglot/core/learning-topics";
import { beforeEach, describe, expect, it } from "vitest";
import { createTopicPicker, type TopicPicker } from "./topic-picker";

let chosen: readonly string[];
let picker: TopicPicker;
const write = (text: string) => {
  picker.type(text);
  picker.add();
};

beforeEach(() => {
  chosen = [];
  picker = createTopicPicker({
    studyWay: {
      topics: () => chosen,
      topicName: (topic) => (topic === "travel" ? "Reisen" : topic),
      chooseTopics: async (wanted) => {
        chosen = wanted;
      },
    },
  });
});

describe("the topics", () => {
  it("are switched by a tap, and a written one stays in view", () => {
    picker.toggle("travel");
    write("beekeeping");
    expect(chosen).toEqual(["travel", "beekeeping"]);
    picker.toggle("beekeeping");
    expect(chosen).toEqual(["travel"]);
    expect(picker.offered()).toContain("beekeeping");
  });

  it("are the offered ones when written by their name, once each", () => {
    write("reisen");
    write("Reisen");
    write("  ");
    expect(chosen).toEqual(["travel"]);
    expect(picker.get().typed).toBe("");
  });

  it("are no more than may be", () => {
    for (let i = 0; i <= MAX_LEARNING_TOPICS; i++) write(`topic ${i}`);
    expect(picker.full()).toBe(true);
    expect(chosen).toHaveLength(MAX_LEARNING_TOPICS);
  });

  it("take what was typed when the learner leaves", () => {
    picker.type("chess");
    picker.stop();
    picker.stop();
    expect(chosen).toEqual(["chess"]);
  });
});
