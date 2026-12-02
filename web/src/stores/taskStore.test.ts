import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/tasks", () => ({
  listTasks: vi.fn(),
  createTask: vi.fn(),
  updateTaskStatus: vi.fn(),
}));

import * as tasksApi from "../api/tasks";
import { useTaskStore } from "./taskStore";

const sample = {
  id: "t1",
  project_id: "p1",
  modality: "image",
  status: "ready",
  media_key: "a.jpg",
  media_bucket: "",
  meta_json: {},
  annotation_version: 0,
};

describe("taskStore", () => {
  beforeEach(() => {
    useTaskStore.setState({
      items: [],
      error: null,
      loading: false,
      statusFilter: "",
    });
    vi.clearAllMocks();
  });

  it("create prepends task", async () => {
    vi.mocked(tasksApi.createTask).mockResolvedValue(sample);
    await useTaskStore.getState().create("p1", {
      modality: "image",
      media_key: "a.jpg",
    });
    expect(useTaskStore.getState().items[0]).toEqual(sample);
  });

  it("loadForProject passes status filter", async () => {
    vi.mocked(tasksApi.listTasks).mockResolvedValue([sample]);
    await useTaskStore.getState().loadForProject("p1", "ready");
    expect(tasksApi.listTasks).toHaveBeenCalledWith("p1", "ready");
    expect(useTaskStore.getState().statusFilter).toBe("ready");
  });

  it("updateStatus replaces item", async () => {
    useTaskStore.setState({ items: [sample] });
    vi.mocked(tasksApi.updateTaskStatus).mockResolvedValue({
      ...sample,
      status: "submitted",
    });
    await useTaskStore.getState().updateStatus("t1", "submitted");
    expect(tasksApi.updateTaskStatus).toHaveBeenCalledWith("t1", "submitted");
    expect(useTaskStore.getState().items[0]?.status).toBe("submitted");
  });
});
