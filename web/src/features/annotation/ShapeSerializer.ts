import type { AnnotationDto, AnnotationOut, AnnotationPutItem, BBoxPayload } from "../../types/annotation";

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

export function fromApiItem(item: AnnotationOut): AnnotationDto | null {
  if (item.ann_type !== "bbox" || !isBBoxPayload(item.payload_json)) {
    return null;
  }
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

export function toPutItem(dto: AnnotationDto): AnnotationPutItem {
  return {
    id: dto.id,
    label_id: dto.label_id,
    ann_type: "bbox",
    payload: dto.payload,
    source: dto.source ?? "human",
    model_name: dto.model_name ?? null,
    status: dto.status ?? "draft",
  };
}
