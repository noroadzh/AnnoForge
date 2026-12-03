export type VideoSpanPayload = {
  t_start: number;
  t_end: number;
};

/** Default frame step (~30fps). */
export const FRAME_STEP_SEC = 1 / 30;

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

export function timeFromTimelineX(x: number, width: number, duration: number): number {
  if (!(width > 0) || !(duration > 0) || !Number.isFinite(x)) return 0;
  const ratio = Math.min(1, Math.max(0, x / width));
  return ratio * duration;
}

export function nudgeTime(t: number, direction: 1 | -1, duration: number): number {
  if (!(duration > 0) || !Number.isFinite(t)) return 0;
  const next = t + direction * FRAME_STEP_SEC;
  return Math.min(duration, Math.max(0, next));
}

export function moveSpan(
  span: VideoSpanPayload,
  delta: number,
  duration: number,
): VideoSpanPayload {
  const len = span.t_end - span.t_start;
  let t_start = span.t_start + delta;
  let t_end = span.t_end + delta;
  if (t_start < 0) {
    t_start = 0;
    t_end = len;
  }
  if (t_end > duration) {
    t_end = duration;
    t_start = Math.max(0, duration - len);
  }
  return { t_start, t_end };
}

export function resizeSpanEdge(
  span: VideoSpanPayload,
  edge: "start" | "end",
  time: number,
  duration: number,
): VideoSpanPayload | null {
  const t = Math.min(duration, Math.max(0, time));
  if (edge === "start") {
    if (t >= span.t_end - 1e-6) return null;
    return { t_start: t, t_end: span.t_end };
  }
  if (t <= span.t_start + 1e-6) return null;
  return { t_start: span.t_start, t_end: t };
}
