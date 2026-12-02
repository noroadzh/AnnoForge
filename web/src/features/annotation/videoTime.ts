import type { AnnotationDto } from "../../types/annotation";
import type { CanvasController } from "./CanvasController";
import { isGeometryAnnType } from "./ShapeSerializer";

export const TIME_EPS_SEC = 0.05;

export async function paintVideoFrameToCanvas(
  video: HTMLVideoElement,
  controller: CanvasController,
): Promise<void> {
  if (!video.videoWidth || !video.videoHeight) return;
  const off = document.createElement("canvas");
  off.width = video.videoWidth;
  off.height = video.videoHeight;
  const ctx = off.getContext("2d");
  if (!ctx) return;
  ctx.drawImage(video, 0, 0);
  const bitmap = await createImageBitmap(off);
  await controller.setBackgroundImage(bitmap);
  controller.fitToView();
}

export function stampGeometryTime(
  items: AnnotationDto[],
  t: number,
): AnnotationDto[] {
  return items.map((item) => {
    if (!isGeometryAnnType(item.ann_type)) return item;
    return {
      ...item,
      payload: { ...(item.payload as Record<string, unknown>), t },
    };
  });
}

export function filterItemsNearTime(
  items: AnnotationDto[],
  currentTime: number,
  eps = TIME_EPS_SEC,
): AnnotationDto[] {
  return items.filter((item) => {
    if (!isGeometryAnnType(item.ann_type)) return true;
    const t = (item.payload as { t?: unknown }).t;
    if (typeof t !== "number") return true;
    return Math.abs(t - currentTime) <= eps;
  });
}
