import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/prelabel", () => ({
  createPrelabelJob: vi.fn(),
  getPrelabelJob: vi.fn(),
  acceptPrelabel: vi.fn(),
}));

import * as prelabelApi from "../api/prelabel";
import { usePrelabelStore } from "./prelabelStore";

describe("prelabelStore", () => {
  beforeEach(() => {
    usePrelabelStore.getState().clear();
    vi.clearAllMocks();
  });

  it("start stores job", async () => {
    vi.mocked(prelabelApi.createPrelabelJob).mockResolvedValue({
      id: "j1",
      project_id: "p1",
      model: "mock-detect",
      task_ids: ["t1"],
      status: "queued",
      progress: 0,
      error: null,
    });
    const job = await usePrelabelStore.getState().start("p1", "t1");
    expect(job?.id).toBe("j1");
    expect(usePrelabelStore.getState().running).toBe(true);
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
});
