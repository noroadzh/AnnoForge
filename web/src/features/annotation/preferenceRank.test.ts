import { describe, expect, it } from "vitest";
import {
  currentHumanRank,
  defaultRankOrder,
  listPreferenceCandidates,
  makePreferenceRank,
  moveRankItem,
  upsertHumanRank,
} from "./preferenceRank";
import type { AnnotationDto } from "../../types/annotation";

describe("preferenceRank", () => {
  it("lists response_* candidates sorted", () => {
    expect(
      listPreferenceCandidates({
        prompt: "Q",
        response_b: "B",
        response_a: "A",
        response_c: "C",
        other: "x",
      }),
    ).toEqual([
      { key: "response_a", label: "A", text: "A" },
      { key: "response_b", label: "B", text: "B" },
      { key: "response_c", label: "C", text: "C" },
    ]);
  });

  it("makePreferenceRank builds payload", () => {
    const item = makePreferenceRank(["response_b", "response_a"]);
    expect(item.ann_type).toBe("preference_rank");
    expect(item.payload).toEqual({ order: ["response_b", "response_a"] });
  });

  it("upsert and currentHumanRank round-trip", () => {
    const items: AnnotationDto[] = [makePreferenceRank(["response_a", "response_b"])];
    const next = upsertHumanRank(items, ["response_b", "response_a"]);
    expect(currentHumanRank(next)).toEqual(["response_b", "response_a"]);
  });

  it("moveRankItem swaps neighbors", () => {
    expect(moveRankItem(["a", "b", "c"], 1, -1)).toEqual(["b", "a", "c"]);
    expect(moveRankItem(["a", "b", "c"], 0, -1)).toEqual(["a", "b", "c"]);
  });

  it("defaultRankOrder follows candidates", () => {
    expect(
      defaultRankOrder(listPreferenceCandidates({ response_a: "A", response_b: "B" })),
    ).toEqual(["response_a", "response_b"]);
  });
});
