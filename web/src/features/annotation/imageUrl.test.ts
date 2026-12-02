import { describe, expect, it, vi, beforeEach } from "vitest";
import { PLACEHOLDER_IMAGE, planImageSource, resolveBackdropUrl } from "./imageUrl";

vi.mock("../../api/media", () => ({
  fetchTaskMediaBlob: vi.fn(),
}));

import { fetchTaskMediaBlob } from "../../api/media";

describe("planImageSource", () => {
  it("prefers override", () => {
    expect(
      planImageSource({
        mediaKey: "demo.jpg",
        taskId: "t1",
        override: "https://example.com/a.png",
      }),
    ).toEqual({ kind: "url", url: "https://example.com/a.png" });
  });

  it("uses http media_key", () => {
    expect(planImageSource({ mediaKey: "https://cdn/x.jpg", taskId: "t1" })).toEqual({
      kind: "url",
      url: "https://cdn/x.jpg",
    });
  });

  it("uses task-media for stored keys", () => {
    expect(planImageSource({ mediaKey: "local/key.jpg", taskId: "t1" })).toEqual({
      kind: "task-media",
      taskId: "t1",
    });
  });

  it("falls back to placeholder when empty", () => {
    expect(planImageSource({ mediaKey: "", taskId: "t1" })).toEqual({
      kind: "placeholder",
    });
  });
});

describe("resolveBackdropUrl", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("creates object URL for task media", async () => {
    const blob = new Blob(["x"], { type: "image/png" });
    vi.mocked(fetchTaskMediaBlob).mockResolvedValue(blob);
    const create = vi.spyOn(URL, "createObjectURL").mockReturnValue("blob:mock");
    const revoke = vi.spyOn(URL, "revokeObjectURL").mockImplementation(() => undefined);
    const handle = await resolveBackdropUrl({
      mediaKey: "p/a.png",
      taskId: "t1",
    });
    expect(handle.url).toBe("blob:mock");
    expect(handle.blob).toBe(blob);
    handle.revoke();
    expect(revoke).toHaveBeenCalledWith("blob:mock");
    create.mockRestore();
    revoke.mockRestore();
  });

  it("falls back to placeholder when media fetch fails", async () => {
    vi.mocked(fetchTaskMediaBlob).mockRejectedValue(new Error("nope"));
    const handle = await resolveBackdropUrl({
      mediaKey: "p/a.png",
      taskId: "t1",
    });
    expect(handle.url).toBe(PLACEHOLDER_IMAGE);
  });
});
