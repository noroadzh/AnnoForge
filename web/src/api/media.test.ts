import { describe, expect, it, vi } from "vitest";
import { modalityForUploadFile, uploadProjectMediaBatch } from "./media";
import type { Task } from "../types/task";

const sample = (id: string, key: string, modality = "image"): Task => ({
  id,
  project_id: "p1",
  modality,
  status: "ready",
  media_key: key,
  media_bucket: "local",
  meta_json: {},
  annotation_version: 0,
});

describe("uploadProjectMediaBatch", () => {
  it("collects successes and continues after failures", async () => {
    const upload = vi
      .fn()
      .mockResolvedValueOnce(sample("t1", "a.png"))
      .mockRejectedValueOnce(new Error("boom"))
      .mockResolvedValueOnce(sample("t3", "c.png"));

    const files = [
      new File([""], "a.png", { type: "image/png" }),
      new File([""], "b.png", { type: "image/png" }),
      new File([""], "c.png", { type: "image/png" }),
    ];
    const result = await uploadProjectMediaBatch("p1", files, upload);

    expect(result.ok.map((t) => t.id)).toEqual(["t1", "t3"]);
    expect(result.failed).toEqual([{ name: "b.png", message: "boom" }]);
    expect(upload).toHaveBeenCalledTimes(3);
    expect(upload).toHaveBeenCalledWith("p1", files[0], "image");
  });

  it("uploads video files with video modality", async () => {
    const upload = vi.fn().mockResolvedValue(sample("v1", "a.mp4", "video"));
    const file = new File([""], "a.mp4", { type: "video/mp4" });
    expect(modalityForUploadFile(file)).toBe("video");
    await uploadProjectMediaBatch("p1", [file], upload);
    expect(upload).toHaveBeenCalledWith("p1", file, "video");
  });

  it("detects audio modality", () => {
    expect(
      modalityForUploadFile(new File([""], "a.wav", { type: "audio/wav" })),
    ).toBe("audio");
  });
});
