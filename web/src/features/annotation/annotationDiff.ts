import type { AnnotationDto } from "../../types/annotation";
import {
  isBBoxPayload,
  isGeometryAnnType,
  isPolygonPayload,
} from "./ShapeSerializer";

export const GEOM_EPS = 1e-3;

export type DiffBucket = {
  added: AnnotationDto[];
  removed: AnnotationDto[];
  changed: AnnotationDto[];
  unchanged: AnnotationDto[];
};

export type DiffKind = "added" | "removed" | "changed" | "unchanged";

function nearlyEq(a: number, b: number): boolean {
  return Math.abs(a - b) <= GEOM_EPS;
}

function geometryEqual(a: AnnotationDto, b: AnnotationDto): boolean {
  if (a.ann_type !== b.ann_type) return false;
  if (a.ann_type === "bbox" && isBBoxPayload(a.payload) && isBBoxPayload(b.payload)) {
    return (
      nearlyEq(a.payload.x, b.payload.x) &&
      nearlyEq(a.payload.y, b.payload.y) &&
      nearlyEq(a.payload.w, b.payload.w) &&
      nearlyEq(a.payload.h, b.payload.h)
    );
  }
  if (
    (a.ann_type === "polygon" || a.ann_type === "segmentation") &&
    isPolygonPayload(a.payload) &&
    isPolygonPayload(b.payload)
  ) {
    // 收窄只对当前作用域生效，回调里的 b.payload 会退回联合类型（TS2339），先取出局部变量
    const bPoints = b.payload.points;
    if (a.payload.points.length !== bPoints.length) return false;
    return a.payload.points.every(
      (p, i) => nearlyEq(p[0], bPoints[i][0]) && nearlyEq(p[1], bPoints[i][1]),
    );
  }
  return false;
}

function stablePayloadJson(payload: unknown): string {
  try {
    return JSON.stringify(payload ?? null);
  } catch {
    return String(payload);
  }
}

function contentEqual(a: AnnotationDto, b: AnnotationDto): boolean {
  if (a.ann_type !== b.ann_type || a.label_id !== b.label_id) return false;
  if (isGeometryAnnType(a.ann_type)) return geometryEqual(a, b);
  return stablePayloadJson(a.payload) === stablePayloadJson(b.payload);
}

function byId(items: AnnotationDto[]): Map<string, AnnotationDto> {
  const m = new Map<string, AnnotationDto>();
  for (const item of items) {
    if (item.id) m.set(item.id, item);
  }
  return m;
}

/** Diff revision snapshot vs current canvas items (keyed by id). */
export function diffAnnotations(
  revisionItems: AnnotationDto[],
  currentItems: AnnotationDto[],
): DiffBucket {
  const rev = byId(revisionItems);
  const cur = byId(currentItems);
  const added: AnnotationDto[] = [];
  const removed: AnnotationDto[] = [];
  const changed: AnnotationDto[] = [];
  const unchanged: AnnotationDto[] = [];

  for (const [id, r] of rev) {
    const c = cur.get(id);
    if (!c) {
      added.push(r);
      continue;
    }
    if (contentEqual(r, c)) unchanged.push(r);
    else changed.push(r);
  }
  for (const [id, c] of cur) {
    if (!rev.has(id)) removed.push(c);
  }
  return { added, removed, changed, unchanged };
}

/** Map revision snapshot row (`payload`) into store-shaped AnnotationDto. */
export function fromRevisionItem(
  raw: Record<string, unknown>,
): AnnotationDto | null {
  const id = typeof raw.id === "string" ? raw.id : undefined;
  const label_id = typeof raw.label_id === "string" ? raw.label_id : null;
  const ann_type = typeof raw.ann_type === "string" ? raw.ann_type : null;
  if (!label_id || !ann_type) return null;
  const payload =
    raw.payload && typeof raw.payload === "object"
      ? (raw.payload as AnnotationDto["payload"])
      : raw.payload_json && typeof raw.payload_json === "object"
        ? (raw.payload_json as AnnotationDto["payload"])
        : null;
  if (!payload) return null;
  return {
    id,
    label_id,
    ann_type,
    payload,
    source: typeof raw.source === "string" ? raw.source : undefined,
    model_name:
      raw.model_name === null || typeof raw.model_name === "string"
        ? (raw.model_name as string | null)
        : undefined,
    status: typeof raw.status === "string" ? raw.status : undefined,
  };
}

export function buildDiffOverlayItems(
  bucket: DiffBucket,
  currentById: Map<string, AnnotationDto>,
): Array<AnnotationDto & { diffKind: DiffKind }> {
  const out: Array<AnnotationDto & { diffKind: DiffKind }> = [];
  for (const item of bucket.unchanged) {
    if (isGeometryAnnType(item.ann_type)) {
      out.push({ ...item, diffKind: "unchanged" });
    }
  }
  for (const item of bucket.added) {
    if (isGeometryAnnType(item.ann_type)) {
      out.push({ ...item, diffKind: "added" });
    }
  }
  for (const item of bucket.removed) {
    if (isGeometryAnnType(item.ann_type)) {
      out.push({ ...item, diffKind: "removed" });
    }
  }
  for (const item of bucket.changed) {
    if (!isGeometryAnnType(item.ann_type) || !item.id) continue;
    out.push({ ...item, diffKind: "changed" });
    const cur = currentById.get(item.id);
    if (cur && isGeometryAnnType(cur.ann_type)) {
      out.push({ ...cur, id: `${cur.id}__current`, diffKind: "removed" });
    }
  }
  return out;
}

export function styleForDiffKind(kind: DiffKind): {
  fill: string;
  stroke: string;
  strokeDashArray?: number[];
} {
  switch (kind) {
    case "added":
      return { fill: "rgba(82, 196, 26, 0.25)", stroke: "#52c41a" };
    case "removed":
      return {
        fill: "rgba(255, 77, 79, 0.2)",
        stroke: "#ff4d4f",
        strokeDashArray: [6, 4],
      };
    case "changed":
      return { fill: "rgba(250, 173, 20, 0.25)", stroke: "#faad14" };
    default:
      return {
        fill: "rgba(0, 0, 0, 0.06)",
        stroke: "#8c8c8c",
        strokeDashArray: [2, 4],
      };
  }
}

export function nonGeometryDiffRows(bucket: DiffBucket): Array<{
  id: string;
  kind: DiffKind;
  ann_type: string;
  label_id: string;
}> {
  const rows: Array<{
    id: string;
    kind: DiffKind;
    ann_type: string;
    label_id: string;
  }> = [];
  const push = (items: AnnotationDto[], kind: DiffKind) => {
    for (const item of items) {
      if (isGeometryAnnType(item.ann_type)) continue;
      rows.push({
        id: item.id ?? "(no-id)",
        kind,
        ann_type: item.ann_type,
        label_id: item.label_id,
      });
    }
  };
  push(bucket.added, "added");
  push(bucket.removed, "removed");
  push(bucket.changed, "changed");
  return rows;
}
