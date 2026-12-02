export type VideoSpanPayload = {
  t_start: number;
  t_end: number;
};

export function normalizeSpan(t0: number, t1: number): VideoSpanPayload | null {
  if (!Number.isFinite(t0) || !Number.isFinite(t1)) return null;
  const t_start = Math.min(t0, t1);
  const t_end = Math.max(t0, t1);
  if (t_end - t_start < 1e-6) return null;
  return { t_start, t_end };
}

export function isVideoSpanItem(item: {
  ann_type: string;
  payload?: Record<string, unknown>;
}): boolean {
  return item.ann_type === "video_span";
}

export function formatSpanLabel(payload: VideoSpanPayload): string {
  return `${payload.t_start.toFixed(2)}s – ${payload.t_end.toFixed(2)}s`;
}
