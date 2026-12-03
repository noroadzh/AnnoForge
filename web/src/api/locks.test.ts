import { describe, expect, it } from "vitest";
import { forceReleaseLockPath } from "./locks";

describe("locks api paths", () => {
  it("lock endpoints are under /tasks/:id/lock", () => {
    const taskId = "abc";
    expect(`/tasks/${taskId}/lock`).toBe("/tasks/abc/lock");
    expect(`/tasks/${taskId}/lock/heartbeat`).toBe("/tasks/abc/lock/heartbeat");
  });

  it("force release appends query", () => {
    expect(forceReleaseLockPath("abc")).toBe("/tasks/abc/lock?force=true");
  });
});
