import type { AnnotationDto } from "../../types/annotation";

export type ClassificationPayload = { label?: string };
export type SpanPayload = { start: number; end: number };

export function isClassification(dto: AnnotationDto): boolean {
  return dto.ann_type === "classification";
}

export function isSpan(dto: AnnotationDto): boolean {
  return dto.ann_type === "span";
}

export function makeClassification(labelId: string): AnnotationDto {
  return {
    label_id: labelId,
    ann_type: "classification",
    payload: { label: labelId },
    source: "human",
    status: "draft",
  };
}

export function makeSpan(labelId: string, start: number, end: number): AnnotationDto {
  return {
    label_id: labelId,
    ann_type: "span",
    payload: { start, end },
    source: "human",
    status: "draft",
  };
}

export function parseSpanOffsets(startRaw: string, endRaw: string): { start: number; end: number } | null {
  const start = Number(startRaw);
  const end = Number(endRaw);
  if (!Number.isFinite(start) || !Number.isFinite(end)) return null;
  if (start < 0 || end <= start) return null;
  return { start: Math.floor(start), end: Math.floor(end) };
}
