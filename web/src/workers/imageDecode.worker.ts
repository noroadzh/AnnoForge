export type ImageDecodeRequest = {
  id: string;
  buffer: ArrayBuffer;
};

export type ImageDecodeResponse =
  | { id: string; ok: true; bitmap: ImageBitmap }
  | { id: string; ok: false; error: string };

type WorkerScope = {
  onmessage: ((ev: MessageEvent<ImageDecodeRequest>) => void) | null;
  postMessage(message: ImageDecodeResponse, transfer?: Transferable[]): void;
};

const workerSelf = self as unknown as WorkerScope;

workerSelf.onmessage = async (ev: MessageEvent<ImageDecodeRequest>) => {
  const { id, buffer } = ev.data;
  try {
    const blob = new Blob([buffer]);
    const bitmap = await createImageBitmap(blob);
    workerSelf.postMessage({ id, ok: true, bitmap }, [bitmap]);
  } catch (err) {
    const message = err instanceof Error ? err.message : "image decode failed";
    workerSelf.postMessage({ id, ok: false, error: message });
  }
};
