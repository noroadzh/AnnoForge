import { describe, expect, it } from "vitest";
import { makeClassification, makeSpan, parseSpanOffsets } from "./textPayload";

describe("textPayload", () => {
  it("builds classification and span items", () => {
    expect(makeClassification("pos").ann_type).toBe("classification");
    expect(makeSpan("ent", 1, 4).payload).toEqual({ start: 1, end: 4 });
  });

  it("validates span offsets", () => {
    expect(parseSpanOffsets("0", "3")).toEqual({ start: 0, end: 3 });
    expect(parseSpanOffsets("3", "1")).toBeNull();
    expect(parseSpanOffsets("a", "2")).toBeNull();
  });
});
