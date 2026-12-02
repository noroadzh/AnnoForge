import { describe, expect, it } from "vitest";
import { clampZoom, computeFitZoom, MAX_ZOOM, MIN_ZOOM } from "./viewport";

describe("viewport helpers", () => {
  it("clamps zoom", () => {
    expect(clampZoom(0.01)).toBe(MIN_ZOOM);
    expect(clampZoom(100)).toBe(MAX_ZOOM);
    expect(clampZoom(1.5)).toBe(1.5);
  });

  it("computes fit zoom", () => {
    expect(computeFitZoom(200, 100, 400, 400)).toBe(0.25);
    expect(computeFitZoom(800, 600, 400, 300)).toBe(2);
  });
});
