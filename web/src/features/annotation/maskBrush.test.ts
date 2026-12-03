import { describe, expect, it } from "vitest";
import { makeMaskAnnotation } from "./maskBrush";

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
});
