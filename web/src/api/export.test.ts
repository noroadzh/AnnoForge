import { describe, expect, it } from "vitest";
import { cocoFilename, exportFilename } from "./export";

describe("exportFilename", () => {
  it("includes project id", () => {
    expect(exportFilename("abc")).toBe("project-abc-annotations.json");
  });
});

describe("cocoFilename", () => {
  it("includes project id and coco suffix", () => {
    expect(cocoFilename("abc")).toBe("project-abc-coco.json");
  });
});
