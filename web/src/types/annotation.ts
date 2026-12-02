export type BBoxPayload = {
  x: number;
  y: number;
  w: number;
  h: number;
};

export type AnnotationDto = {
  id?: string;
  label_id: string;
  ann_type: "bbox" | string;
  payload: BBoxPayload;
  source?: string;
  model_name?: string | null;
  status?: string;
};

export type AnnotationOut = {
  id: string;
  label_id: string;
  ann_type: string;
  payload_json: Record<string, unknown>;
  source: string;
  model_name: string | null;
  status: string;
};

export type AnnotationListOut = {
  version: number;
  items: AnnotationOut[];
};

export type AnnotationPutItem = {
  id?: string;
  label_id: string;
  ann_type: string;
  payload: BBoxPayload;
  source?: string;
  model_name?: string | null;
  status?: string;
};
