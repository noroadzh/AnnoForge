/** Pixel mask annotation helpers (1.0 brush + PNG). */

export type MaskPayload = {
  width: number;
  height: number;
  png_b64: string;
};

export function makeMaskAnnotation(
  labelId: string,
  payload: MaskPayload,
): {
  label_id: string;
  ann_type: "mask";
  payload: MaskPayload;
  source: "human";
  status: "draft";
} {
  return {
    label_id: labelId.trim() || "mask",
    ann_type: "mask",
    payload,
    source: "human",
    status: "draft",
  };
}

/** Encode canvas image data as PNG base64 (no data: prefix). */
export function canvasToPngB64(canvas: HTMLCanvasElement): string {
  const dataUrl = canvas.toDataURL("image/png");
  const i = dataUrl.indexOf(",");
  return i >= 0 ? dataUrl.slice(i + 1) : dataUrl;
}

export function createMaskCanvas(width: number, height: number): HTMLCanvasElement {
  const c = document.createElement("canvas");
  c.width = Math.max(1, Math.floor(width));
  c.height = Math.max(1, Math.floor(height));
  const ctx = c.getContext("2d");
  if (ctx) {
    ctx.fillStyle = "rgba(0,0,0,0)";
    ctx.clearRect(0, 0, c.width, c.height);
  }
  return c;
}

export function paintDisk(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  radius: number,
  color = "rgba(0,0,0,1)",
): void {
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.arc(x, y, Math.max(1, radius), 0, Math.PI * 2);
  ctx.fill();
}

export function clearMask(ctx: CanvasRenderingContext2D, width: number, height: number): void {
  ctx.clearRect(0, 0, width, height);
}
