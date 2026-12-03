/** Pixel mask annotation helpers (O6). */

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
