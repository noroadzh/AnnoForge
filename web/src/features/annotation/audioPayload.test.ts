import { describe, expect, it } from "vitest";
import {
  isAudioSpan,
  makeAudioSpan,
  parseAudioSpanTimes,
} from "./audioPayload";

describe("audioPayload", () => {
  it("makeAudioSpan builds payload", () => {
    const item = makeAudioSpan("speech", 1.2, 3.4);
    expect(item.ann_type).toBe("audio_span");
    expect(item.payload).toEqual({ start: 1.2, end: 3.4 });
    expect(item.label_id).toBe("speech");
  });

  it("parseAudioSpanTimes validates order", () => {
    expect(parseAudioSpanTimes("1", "2")).toEqual({ start: 1, end: 2 });
    expect(parseAudioSpanTimes("2", "1")).toBeNull();
    expect(parseAudioSpanTimes("x", "1")).toBeNull();
  });

  it("isAudioSpan detects type", () => {
    expect(isAudioSpan(makeAudioSpan("a", 0, 1))).toBe(true);
    expect(isAudioSpan({ label_id: "x", ann_type: "bbox", payload: {} })).toBe(false);
  });
});
