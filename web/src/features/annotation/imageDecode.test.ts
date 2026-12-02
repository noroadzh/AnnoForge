import { describe, expect, it } from "vitest";
import { decodeImageBitmap } from "./imageDecode";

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

describe("decodeImageBitmap", () => {
  it("resolves ImageBitmap from worker success message", async () => {
    const bitmap = { width: 10, height: 10 } as ImageBitmap;
    const WorkerImpl = mockWorker((req, post) => {
      post({ id: req.id, ok: true, bitmap });
    });
    const blob = new Blob([new Uint8Array([1, 2, 3])], { type: "image/png" });
    const result = await decodeImageBitmap(blob, () => new WorkerImpl(""));
    expect(result).toBe(bitmap);
  });

  it("rejects when worker reports failure", async () => {
    const WorkerImpl = mockWorker((req, post) => {
      post({ id: req.id, ok: false, error: "decode failed" });
    });
    const blob = new Blob([new Uint8Array([1])], { type: "image/png" });
    await expect(decodeImageBitmap(blob, () => new WorkerImpl(""))).rejects.toThrow(
      "decode failed",
    );
  });

  it("rejects when worker construction throws", async () => {
    const blob = new Blob([new Uint8Array([1])], { type: "image/png" });
    await expect(
      decodeImageBitmap(blob, () => {
        throw new Error("no worker");
      }),
    ).rejects.toThrow("no worker");
  });
});
