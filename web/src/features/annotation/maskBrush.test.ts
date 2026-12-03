import { describe, expect, it } from "vitest";
import {
  canvasToPngB64,
  clearMask,
  createMaskCanvas,
  makeMaskAnnotation,
  paintDisk,
} from "./maskBrush";

describe("maskBrush", () => {
  it("builds mask annotation", () => {
    const item = makeMaskAnnotation("seg", {
      width: 10,
      height: 8,
      png_b64: "aaa",
    });
    expect(item.ann_type).toBe("mask");
    expect(item.payload).toEqual({ width: 10, height: 8, png_b64: "aaa" });
  });

  it("paints and clears on a mask canvas", () => {
    const c = createMaskCanvas(40, 30);
    expect(c.width).toBe(40);
    expect(c.height).toBe(30);
    const ctx = c.getContext("2d");
    expect(ctx).toBeTruthy();
    if (!ctx) return;
    const blank = canvasToPngB64(c);
    paintDisk(ctx, 10, 10, 4);
    const painted = canvasToPngB64(c);
    expect(painted.length).toBeGreaterThan(10);
    expect(painted).not.toBe(blank);
    expect(c.width).toBe(40);
    expect(c.height).toBe(30);
    clearMask(ctx, c.width, c.height);
    const cleared = canvasToPngB64(c);
    expect(cleared).toBe(blank);
    expect(c.width).toBe(40);
    expect(c.height).toBe(30);
  });
});
