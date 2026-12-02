import { describe, expect, it } from "vitest";
import { decodeImageBitmap } from "./imageDecode";
import {
  IMAGE_OPEN_BUDGET_MS,
  measureDecodeMs,
  withinImageOpenBudget,
} from "./imageOpenBudget";

function mockWorker(
  handler: (
    req: { id: string; buffer: ArrayBuffer },
    post: (data: unknown) => void,
  ) => void,
) {
  return class MockWorker {
    onmessage: ((ev: MessageEvent) => void) | null = null;
    onerror: ((ev: ErrorEvent) => void) | null = null;
    postMessage(data: { id: string; buffer: ArrayBuffer }) {
      queueMicrotask(() => {
        handler(data, (out) => {
          this.onmessage?.({ data: out } as MessageEvent);
        });
      });
    }
    terminate() {}
  } as unknown as typeof Worker;
}

describe("imageOpenBudget (NFR-01)", () => {
  it("defines 3s budget", () => {
    expect(IMAGE_OPEN_BUDGET_MS).toBe(3000);
  });

  it("decode path completes within budget", async () => {
    const bitmap = { width: 1920, height: 1080 } as ImageBitmap;
    const WorkerImpl = mockWorker((req, post) => {
      post({ id: req.id, ok: true, bitmap });
    });
    // ~2MP-ish payload size (bytes only; decode mocked)
    const blob = new Blob([new Uint8Array(2_000_000)], { type: "image/jpeg" });
    const elapsed = await measureDecodeMs(() =>
      decodeImageBitmap(blob, () => new WorkerImpl("")),
    );
    expect(withinImageOpenBudget(elapsed)).toBe(true);
  });
});
