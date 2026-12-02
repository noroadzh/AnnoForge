import { describe, expect, it } from "vitest";
import { buildCreatePrelabelBody } from "./prelabel";
import { DEFAULT_PRELABEL_MODEL } from "../types/prelabel";

describe("buildCreatePrelabelBody", () => {
  it("targets single task with mock-detect", () => {
    expect(buildCreatePrelabelBody("t1")).toEqual({
      model: DEFAULT_PRELABEL_MODEL,
      task_ids: ["t1"],
      params: {},
    });
  });

  it("uses selected model", () => {
    expect(buildCreatePrelabelBody("t1", "yolo-detect")).toEqual({
      model: "yolo-detect",
      task_ids: ["t1"],
      params: {},
    });
  });
});
