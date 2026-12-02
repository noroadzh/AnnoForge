import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/tasks", () => ({
  listTasks: vi.fn(),
  createTask: vi.fn(),
}));

import * as tasksApi from "../api/tasks";
import { useTaskStore } from "./taskStore";

describe("taskStore", () => {
  beforeEach(() => {
    useTaskStore.setState({ items: [], error: null, loading: false });
    vi.clearAllMocks();
  });

  it("create prepends task", async () => {
    const task = {
      id: "t1",
      project_id: "p1",
      modality: "image",
      status: "ready",
      media_key: "a.jpg",
      media_bucket: "",
      meta_json: {},
      annotation_version: 0,
    };
    vi.mocked(tasksApi.createTask).mockResolvedValue(task);
    await useTaskStore.getState().create("p1", {
      modality: "image",
      media_key: "a.jpg",
    });
    expect(useTaskStore.getState().items[0]).toEqual(task);
  });
});
