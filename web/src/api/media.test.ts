import { describe, expect, it, vi } from "vitest";
import { uploadProjectMediaBatch } from "./media";
import type { Task } from "../types/task";

const sample = (id: string, key: string): Task => ({
  id,
  project_id: "p1",
  modality: "image",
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
  });
});
