import { describe, expect, it } from "vitest";
import { exportFilename } from "./export";

describe("exportFilename", () => {
  it("includes project id", () => {
    expect(exportFilename("abc")).toBe("project-abc-annotations.json");
  });
});
