import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/prelabel", () => ({
  createPrelabelJob: vi.fn(),
  getPrelabelJob: vi.fn(),
  retryPrelabelJob: vi.fn(),
  acceptPrelabel: vi.fn(),
}));

vi.mock("../api/mlModels", () => ({
  listMlModelsOrFallback: vi.fn(),
}));

import * as mlModelsApi from "../api/mlModels";
import * as prelabelApi from "../api/prelabel";
import { usePrelabelStore } from "./prelabelStore";

describe("prelabelStore", () => {
  beforeEach(() => {
    usePrelabelStore.getState().clear();
    vi.clearAllMocks();
  });

  it("start stores job with selected model", async () => {
    usePrelabelStore.getState().setSelectedModel("yolo-detect");
    vi.mocked(prelabelApi.createPrelabelJob).mockResolvedValue({
      id: "j1",
      project_id: "p1",
      model: "yolo-detect",
      task_ids: ["t1"],
      status: "queued",
      progress: 0,
      error: null,
    });
    const job = await usePrelabelStore.getState().start("p1", "t1");
    expect(job?.id).toBe("j1");
    expect(prelabelApi.createPrelabelJob).toHaveBeenCalledWith({
      projectId: "p1",
      taskIds: ["t1"],
      model: "yolo-detect",
      params: {},
    });
    expect(usePrelabelStore.getState().running).toBe(true);
  });

  it("start accepts multiple task ids", async () => {
    usePrelabelStore.getState().setSelectedModel("mock-detect");
    vi.mocked(prelabelApi.createPrelabelJob).mockResolvedValue({
      id: "j2",
      project_id: "p1",
      model: "mock-detect",
      task_ids: ["t1", "t2"],
      status: "queued",
      progress: 0,
      error: null,
    });
    const job = await usePrelabelStore.getState().start("p1", ["t1", "t2"]);
    expect(job?.id).toBe("j2");
    expect(prelabelApi.createPrelabelJob).toHaveBeenCalledWith({
      projectId: "p1",
      taskIds: ["t1", "t2"],
      model: "mock-detect",
      params: {},
    });
  });

  it("start forwards video times params", async () => {
    usePrelabelStore.getState().setSelectedModel("yolo-detect");
    vi.mocked(prelabelApi.createPrelabelJob).mockResolvedValue({
      id: "j3",
      project_id: "p1",
      model: "yolo-detect",
      task_ids: ["t1"],
      status: "queued",
      progress: 0,
      error: null,
    });
    await usePrelabelStore.getState().start("p1", "t1", { times: [12.5] });
    expect(prelabelApi.createPrelabelJob).toHaveBeenCalledWith({
      projectId: "p1",
      taskIds: ["t1"],
      model: "yolo-detect",
      params: { times: [12.5] },
    });
  });

  it("pollUntilDone stops on succeeded", async () => {
    vi.mocked(prelabelApi.getPrelabelJob)
      .mockResolvedValueOnce({
        id: "j1",
        project_id: "p1",
        model: "mock-detect",
        task_ids: ["t1"],
        status: "running",
        progress: 50,
        error: null,
      })
      .mockResolvedValueOnce({
        id: "j1",
        project_id: "p1",
        model: "mock-detect",
        task_ids: ["t1"],
        status: "succeeded",
        progress: 100,
        error: null,
      });
    const job = await usePrelabelStore.getState().pollUntilDone("j1", {
      intervalMs: 0,
    });
    expect(job?.status).toBe("succeeded");
    expect(usePrelabelStore.getState().running).toBe(false);
  });

  it("retry calls retry API", async () => {
    usePrelabelStore.setState({
      job: {
        id: "j1",
        project_id: "p1",
        model: "yolo-detect",
        task_ids: ["t1"],
        status: "failed",
        progress: 0,
        error: "boom",
      },
    });
    vi.mocked(prelabelApi.retryPrelabelJob).mockResolvedValue({
      id: "j1",
      project_id: "p1",
      model: "yolo-detect",
      task_ids: ["t1"],
      status: "queued",
      progress: 0,
      error: null,
    });
    const job = await usePrelabelStore.getState().retry();
    expect(job?.status).toBe("queued");
    expect(prelabelApi.retryPrelabelJob).toHaveBeenCalledWith("j1");
  });

  it("loadModels updates list", async () => {
    vi.mocked(mlModelsApi.listMlModelsOrFallback).mockResolvedValue([
      { name: "yolo-detect", modalities: ["image"], mode: "stub" },
    ]);
    await usePrelabelStore.getState().loadModels();
    expect(usePrelabelStore.getState().models[0]?.name).toBe("yolo-detect");
    expect(usePrelabelStore.getState().selectedModel).toBe("yolo-detect");
  });
});
