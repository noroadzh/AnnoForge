export const MIN_ZOOM = 0.1;
export const MAX_ZOOM = 8;

export function clampZoom(zoom: number): number {
  return Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, zoom));
}

export function computeFitZoom(
  viewW: number,
  viewH: number,
  imageW: number,
  imageH: number,
): number {
  if (imageW <= 0 || imageH <= 0 || viewW <= 0 || viewH <= 0) return 1;
  return clampZoom(Math.min(viewW / imageW, viewH / imageH));
}
