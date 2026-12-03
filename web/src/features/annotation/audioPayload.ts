import type { AnnotationDto } from "../../types/annotation";

export type AudioSpanPayload = {
  start: number;
  end: number;
};

export function isAudioSpan(item: AnnotationDto): boolean {
  return item.ann_type === "audio_span";
}

export function makeAudioSpan(
  labelId: string,
  start: number,
  end: number,
): AnnotationDto {
  return {
    label_id: labelId.trim() || "audio",
    ann_type: "audio_span",
    payload: { start, end } satisfies AudioSpanPayload,
    source: "human",
    status: "draft",
  };
}

export function parseAudioSpanTimes(
  startRaw: string,
  endRaw: string,
): { start: number; end: number } | null {
  const start = Number(startRaw);
  const end = Number(endRaw);
  if (!Number.isFinite(start) || !Number.isFinite(end)) return null;
  if (end <= start || start < 0) return null;
  return { start, end };
}

export function timeFromWaveX(x: number, width: number, duration: number): number {
  if (!(width > 0) || !(duration > 0) || !Number.isFinite(x)) return 0;
  const ratio = Math.min(1, Math.max(0, x / width));
  return ratio * duration;
}

export function normalizeDragTimes(
  t0: number,
  t1: number,
  minDelta: number,
): { start: number; end: number } | null {
  if (!Number.isFinite(t0) || !Number.isFinite(t1)) return null;
  const start = Math.min(t0, t1);
  const end = Math.max(t0, t1);
  if (end - start < minDelta) return null;
  return { start, end };
}
