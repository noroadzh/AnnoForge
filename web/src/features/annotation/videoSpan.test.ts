import { describe, expect, it } from "vitest";
import {
  FRAME_STEP_SEC,
  formatSpanLabel,
  isVideoSpanItem,
  moveSpan,
  normalizeSpan,
  nudgeTime,
  resizeSpanEdge,
  timeFromTimelineX,
} from "./videoSpan";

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

describe("timeline helpers", () => {
  it("maps x to time", () => {
    expect(timeFromTimelineX(50, 100, 10)).toBe(5);
    expect(timeFromTimelineX(-1, 100, 10)).toBe(0);
  });

  it("nudges time by frame step", () => {
    expect(nudgeTime(1, 1, 10)).toBeCloseTo(1 + FRAME_STEP_SEC);
    expect(nudgeTime(0, -1, 10)).toBe(0);
    expect(nudgeTime(10, 1, 10)).toBe(10);
  });

  it("moves and resizes spans within duration", () => {
    expect(moveSpan({ t_start: 1, t_end: 2 }, 0.5, 10)).toEqual({
      t_start: 1.5,
      t_end: 2.5,
    });
    expect(moveSpan({ t_start: 0, t_end: 1 }, -0.5, 10)).toEqual({
      t_start: 0,
      t_end: 1,
    });
    expect(resizeSpanEdge({ t_start: 1, t_end: 3 }, "start", 1.5, 10)).toEqual({
      t_start: 1.5,
      t_end: 3,
    });
    expect(resizeSpanEdge({ t_start: 1, t_end: 3 }, "end", 2.5, 10)).toEqual({
      t_start: 1,
      t_end: 2.5,
    });
    expect(resizeSpanEdge({ t_start: 1, t_end: 3 }, "start", 3, 10)).toBeNull();
  });
});
