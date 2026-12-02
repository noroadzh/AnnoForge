import { describe, expect, it } from "vitest";
import {
  cocoFilename,
  exportFilename,
  yoloFilename,
  yoloZipFilename,
} from "./export";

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

describe("yoloFilename", () => {
  it("includes project id and yolo suffix", () => {
    expect(yoloFilename("abc")).toBe("project-abc-yolo.json");
  });
});

describe("yoloZipFilename", () => {
  it("includes project id and zip suffix", () => {
    expect(yoloZipFilename("abc")).toBe("project-abc-yolo.zip");
  });
});
