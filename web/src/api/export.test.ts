import { describe, expect, it } from "vitest";
import {
  cocoFilename,
  exportFilename,
  preferencesFilename,
  vocZipFilename,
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

describe("vocZipFilename", () => {
  it("includes project id and voc zip suffix", () => {
    expect(vocZipFilename("abc")).toBe("project-abc-voc.zip");
  });
});

describe("preferencesFilename", () => {
  it("includes project id and preferences suffix", () => {
    expect(preferencesFilename("abc")).toBe("project-abc-preferences.json");
  });
});
