import { describe, expect, it } from "vitest";
import { buildListTasksPath } from "./tasks";

describe("buildListTasksPath", () => {
  it("omits status when empty", () => {
    expect(buildListTasksPath("p1")).toBe("/projects/p1/tasks");
    expect(buildListTasksPath("p1", "")).toBe("/projects/p1/tasks");
  });

  it("appends status query", () => {
    expect(buildListTasksPath("p1", "ready")).toBe(
      "/projects/p1/tasks?status=ready",
    );
  });
});
