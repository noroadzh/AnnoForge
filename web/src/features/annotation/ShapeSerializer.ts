import type {
  AnnotationDto,
  AnnotationOut,
  AnnotationPutItem,
  BBoxPayload,
  PolygonPayload,
} from "../../types/annotation";

export function isBBoxPayload(value: unknown): value is BBoxPayload {
  if (!value || typeof value !== "object") return false;
  const v = value as Record<string, unknown>;
  return (
    typeof v.x === "number" &&
    typeof v.y === "number" &&
    typeof v.w === "number" &&
    typeof v.h === "number"
  );
}

export function isPolygonPayload(value: unknown): value is PolygonPayload {
  if (!value || typeof value !== "object") return false;
  const points = (value as Record<string, unknown>).points;
  if (!Array.isArray(points) || points.length < 3) return false;
  return points.every(
    (p) =>
      Array.isArray(p) &&
      p.length >= 2 &&
      typeof p[0] === "number" &&
      typeof p[1] === "number",
  );
}

export function payloadFromRect(params: {
  left: number;
  top: number;
  width: number;
  height: number;
  scaleX?: number;
  scaleY?: number;
}): BBoxPayload {
  const sx = params.scaleX ?? 1;
  const sy = params.scaleY ?? 1;
  return {
    x: params.left,
    y: params.top,
    w: Math.max(0, params.width * sx),
    h: Math.max(0, params.height * sy),
  };
}

export function rectPropsFromPayload(payload: BBoxPayload): {
  left: number;
  top: number;
  width: number;
  height: number;
} {
  return {
    left: payload.x,
    top: payload.y,
    width: payload.w,
    height: payload.h,
  };
}

export function payloadFromPolygonPoints(
  points: Array<{ x: number; y: number }>,
): PolygonPayload | null {
  if (points.length < 3) return null;
  return {
    points: points.map((p) => [p.x, p.y] as [number, number]),
  };
}

export function polygonPointsFromPayload(
  payload: PolygonPayload,
): Array<{ x: number; y: number }> {
  return payload.points.map(([x, y]) => ({ x, y }));
}

export function fromApiItem(item: AnnotationOut): AnnotationDto | null {
  if (item.ann_type === "bbox") {
    if (!isBBoxPayload(item.payload_json)) return null;
    return {
      id: item.id,
      label_id: item.label_id,
      ann_type: "bbox",
      payload: {
        x: item.payload_json.x,
        y: item.payload_json.y,
        w: item.payload_json.w,
        h: item.payload_json.h,
      },
      source: item.source,
      model_name: item.model_name,
      status: item.status,
    };
  }
  if (item.ann_type === "polygon" || item.ann_type === "segmentation") {
    if (!isPolygonPayload(item.payload_json)) return null;
    return {
      id: item.id,
      label_id: item.label_id,
      ann_type: item.ann_type,
      payload: {
        points: item.payload_json.points.map(
          (p) => [p[0], p[1]] as [number, number],
        ),
      },
      source: item.source,
      model_name: item.model_name,
      status: item.status,
    };
  }
  // Opaque passthrough for non-geometry types (e.g. preference_pair)
  return {
    id: item.id,
    label_id: item.label_id,
    ann_type: item.ann_type,
    payload: { ...item.payload_json },
    source: item.source,
    model_name: item.model_name,
    status: item.status,
  };
}

export function isGeometryAnnType(annType: string): boolean {
  return annType === "bbox" || annType === "polygon" || annType === "segmentation";
}

export function toPutItem(dto: AnnotationDto): AnnotationPutItem {
  return {
    id: dto.id,
    label_id: dto.label_id,
    ann_type: dto.ann_type,
    payload: dto.payload,
    source: dto.source ?? "human",
    model_name: dto.model_name ?? null,
    status: dto.status ?? "draft",
  };
}
