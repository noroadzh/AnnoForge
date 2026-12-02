import { describe, expect, it, vi, beforeEach, afterEach } from "vitest";
import { listMlModelsOrFallback } from "./mlModels";
import { FALLBACK_PRELABEL_MODELS } from "../types/prelabel";

describe("listMlModelsOrFallback", () => {
  beforeEach(() => {
    vi.stubGlobal("fetch", vi.fn());
  });
  afterEach(() => {
    vi.unstubAllGlobals();
  });

  it("returns API models when available", async () => {
    vi.mocked(fetch).mockResolvedValue(
      new Response(
        JSON.stringify({
          models: [{ name: "yolo-detect", modalities: ["image"], mode: "stub" }],
        }),
        { status: 200 },
      ),
    );
    const models = await listMlModelsOrFallback();
    expect(models).toEqual([
      { name: "yolo-detect", modalities: ["image"], mode: "stub" },
    ]);
  });

  it("falls back when request fails", async () => {
    vi.mocked(fetch).mockRejectedValue(new Error("offline"));
    const models = await listMlModelsOrFallback();
    expect(models).toEqual([...FALLBACK_PRELABEL_MODELS]);
    expect(models.map((m) => m.name)).toContain("sam-segment");
    expect(models.map((m) => m.name)).toContain("llm-preference");
  });
});
