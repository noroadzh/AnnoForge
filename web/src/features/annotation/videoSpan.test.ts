import { describe, expect, it } from "vitest";
import { formatSpanLabel, isVideoSpanItem, normalizeSpan } from "./videoSpan";

describe("normalizeSpan", () => {
  it("orders times", () => {
    expect(normalizeSpan(3, 1)).toEqual({ t_start: 1, t_end: 3 });
  });

  it("rejects zero length", () => {
    expect(normalizeSpan(2, 2)).toBeNull();
  });
});

describe("isVideoSpanItem", () => {
  it("detects type", () => {
    expect(isVideoSpanItem({ ann_type: "video_span" })).toBe(true);
    expect(isVideoSpanItem({ ann_type: "bbox" })).toBe(false);
  });
});

describe("formatSpanLabel", () => {
  it("formats range", () => {
    expect(formatSpanLabel({ t_start: 1, t_end: 2.5 })).toContain("1.00s");
  });
});
