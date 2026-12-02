import type { ImageDecodeRequest, ImageDecodeResponse } from "../../workers/imageDecode.worker";

export type { ImageDecodeRequest, ImageDecodeResponse };

export function createImageDecodeWorker(): Worker {
  return new Worker(new URL("../../workers/imageDecode.worker.ts", import.meta.url), {
    type: "module",
  });
}

let nextId = 0;

function nextDecodeId(): string {
  nextId += 1;
  return `decode-${nextId}`;
}

export async function decodeImageBitmap(
  blob: Blob,
  createWorker: () => Worker = createImageDecodeWorker,
): Promise<ImageBitmap> {
  const buffer = await blob.arrayBuffer();
  const worker = createWorker();
  const id = nextDecodeId();

  return new Promise<ImageBitmap>((resolve, reject) => {
    const cleanup = () => {
      worker.onmessage = null;
      worker.onerror = null;
      worker.terminate();
    };

    worker.onmessage = (ev: MessageEvent<ImageDecodeResponse>) => {
      const data = ev.data;
      if (!data || data.id !== id) return;
      cleanup();
      if (data.ok) {
        resolve(data.bitmap);
      } else {
        reject(new Error(data.error || "image decode failed"));
      }
    };

    worker.onerror = (ev: ErrorEvent) => {
      cleanup();
      reject(ev.error instanceof Error ? ev.error : new Error(ev.message || "worker error"));
    };

    const request: ImageDecodeRequest = { id, buffer };
    worker.postMessage(request, [buffer]);
  });
}
