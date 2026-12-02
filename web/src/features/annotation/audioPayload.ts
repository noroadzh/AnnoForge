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
