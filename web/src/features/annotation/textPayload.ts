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

export type TextSegment = { text: string; span: boolean };

export function splitTextBySpans(
  text: string,
  spans: { start: number; end: number }[],
): TextSegment[] {
  if (!text) return [];
  const len = text.length;
  const normalized = spans
    .map((s) => ({
      start: Math.max(0, Math.min(len, Math.floor(s.start))),
      end: Math.max(0, Math.min(len, Math.floor(s.end))),
    }))
    .filter((s) => s.end > s.start)
    .sort((a, b) => a.start - b.start || a.end - b.end);

  const covered: boolean[] = Array.from({ length: len }, () => false);
  for (const s of normalized) {
    for (let i = s.start; i < s.end; i++) {
      if (!covered[i]) covered[i] = true;
    }
  }

  const out: TextSegment[] = [];
  let i = 0;
  while (i < len) {
    const flag = covered[i]!;
    let j = i + 1;
    while (j < len && covered[j] === flag) j++;
    out.push({ text: text.slice(i, j), span: flag });
    i = j;
  }
  return out;
}

function nodeOffsetWithinRoot(root: Node, target: Node, offset: number): number | null {
  if (!root.contains(target)) return null;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  let total = 0;
  let node = walker.nextNode();
  while (node) {
    if (node === target) return total + offset;
    total += node.textContent?.length ?? 0;
    node = walker.nextNode();
  }
  return null;
}

export function offsetsFromSelection(
  root: Node,
  selection: Selection | null,
): { start: number; end: number } | null {
  if (!selection || selection.rangeCount === 0 || selection.isCollapsed) return null;
  const range = selection.getRangeAt(0);
  const a = nodeOffsetWithinRoot(root, range.startContainer, range.startOffset);
  const b = nodeOffsetWithinRoot(root, range.endContainer, range.endOffset);
  if (a == null || b == null) return null;
  const start = Math.min(a, b);
  const end = Math.max(a, b);
  if (end <= start) return null;
  return { start, end };
}
