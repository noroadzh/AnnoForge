import { describe, expect, it } from "vitest";
import {
  isPreferencePair,
  makePreferencePair,
  readPreferenceMeta,
  upsertHumanPreference,
} from "./preferencePayload";
import type { AnnotationDto } from "../../types/annotation";

describe("preferencePayload", () => {
  it("makePreferencePair builds payload", () => {
    const item = makePreferencePair("a");
    expect(item.ann_type).toBe("preference_pair");
    expect(item.payload).toEqual({
      a_ref: "response_a",
      b_ref: "response_b",
      chosen: "a",
    });
    expect(item.source).toBe("human");
  });

  it("isPreferencePair detects type", () => {
    expect(isPreferencePair(makePreferencePair("tie"))).toBe(true);
    expect(isPreferencePair({ label_id: "x", ann_type: "bbox", payload: {} })).toBe(
      false,
    );
  });

  it("readPreferenceMeta reads strings", () => {
    expect(
      readPreferenceMeta({
        prompt: "Q?",
        response_a: "A",
        response_b: "B",
      }),
    ).toEqual({ prompt: "Q?", response_a: "A", response_b: "B" });
    expect(readPreferenceMeta(null)).toEqual({
      prompt: "",
      response_a: "",
      response_b: "",
    });
  });

  it("upsertHumanPreference replaces human pair keeps candidates", () => {
    const items: AnnotationDto[] = [
      {
        label_id: "llm",
        ann_type: "preference_pair",
        payload: { a_ref: "response_a", b_ref: "response_b", chosen: "b" },
        source: "model",
        status: "candidate",
      },
      makePreferencePair("a"),
    ];
    const next = upsertHumanPreference(items, "tie");
    expect(next.filter((i) => i.source === "model")).toHaveLength(1);
    const human = next.find((i) => i.source === "human");
    expect(human?.payload).toMatchObject({ chosen: "tie" });
  });
});
