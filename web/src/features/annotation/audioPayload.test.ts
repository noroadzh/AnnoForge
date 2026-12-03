import { describe, expect, it } from "vitest";
import {
  isAudioSpan,
  makeAudioSpan,
  normalizeDragTimes,
  parseAudioSpanTimes,
  timeFromWaveX,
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

  it("maps wave x to time and clamps", () => {
    expect(timeFromWaveX(0, 100, 10)).toBe(0);
    expect(timeFromWaveX(50, 100, 10)).toBe(5);
    expect(timeFromWaveX(100, 100, 10)).toBe(10);
    expect(timeFromWaveX(-5, 100, 10)).toBe(0);
    expect(timeFromWaveX(200, 100, 10)).toBe(10);
    expect(timeFromWaveX(50, 0, 10)).toBe(0);
  });

  it("normalizes drag times with min delta", () => {
    expect(normalizeDragTimes(3, 1, 0.02)).toEqual({ start: 1, end: 3 });
    expect(normalizeDragTimes(1, 1.01, 0.02)).toBeNull();
    expect(normalizeDragTimes(1, 1.05, 0.02)).toEqual({ start: 1, end: 1.05 });
  });
});
