import { beforeEach, describe, expect, it, vi } from "vitest";
import { ApiError } from "../api/http";

vi.mock("../api/annotations", () => ({
  getAnnotations: vi.fn(),
  putAnnotations: vi.fn(),
}));

import * as annotationsApi from "../api/annotations";
import { useAnnotationStore } from "./annotationStore";

describe("annotationStore", () => {
  beforeEach(() => {
    useAnnotationStore.getState().clear();
    vi.clearAllMocks();
  });

  it("load maps bbox items and version", async () => {
    vi.mocked(annotationsApi.getAnnotations).mockResolvedValue({
      version: 2,
      items: [
        {
          id: "a1",
          label_id: "car",
          ann_type: "bbox",
          payload_json: { x: 1, y: 2, w: 3, h: 4 },
          source: "human",
          model_name: null,
          status: "draft",
        },
      ],
    });
    await useAnnotationStore.getState().load("t1");
    expect(useAnnotationStore.getState().version).toBe(2);
    expect(useAnnotationStore.getState().items).toHaveLength(1);
    expect(useAnnotationStore.getState().dirty).toBe(false);
  });

  it("save success updates version", async () => {
    useAnnotationStore.setState({ taskId: "t1", version: 0 });
    vi.mocked(annotationsApi.putAnnotations).mockResolvedValue({
      version: 1,
      items: [],
    });
    const ok = await useAnnotationStore.getState().save([]);
    expect(ok).toBe(true);
    expect(useAnnotationStore.getState().version).toBe(1);
    expect(useAnnotationStore.getState().conflict).toBe(false);
  });

  it("save 409 sets conflict", async () => {
    useAnnotationStore.setState({ taskId: "t1", version: 0 });
    vi.mocked(annotationsApi.putAnnotations).mockRejectedValue(
      new ApiError("VERSION_CONFLICT", "conflict", 409),
    );
    const ok = await useAnnotationStore.getState().save([]);
    expect(ok).toBe(false);
    expect(useAnnotationStore.getState().conflict).toBe(true);
  });
});
