export type BBoxPayload = {
  x: number;
  y: number;
  w: number;
  h: number;
};

export type PolygonPayload = {
  points: [number, number][];
};

export type PreferencePairPayload = {
  a_ref: string;
  b_ref: string;
  chosen: "a" | "b" | "tie" | string;
};

export type PreferenceRankPayload = {
  order: string[];
};

export type AnnotationPayload =
  | BBoxPayload
  | PolygonPayload
  | PreferencePairPayload
  | PreferenceRankPayload
  | Record<string, unknown>;

export type AnnotationDto = {
  id?: string;
  label_id: string;
  ann_type: "bbox" | "polygon" | string;
  payload: AnnotationPayload;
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
  payload: AnnotationPayload;
  source?: string;
  model_name?: string | null;
  status?: string;
};
