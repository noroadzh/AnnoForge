export type Task = {
  id: string;
  project_id: string;
  modality: string;
  status: string;
  media_key: string;
  media_bucket: string;
  meta_json: Record<string, unknown>;
  annotation_version: number;
};

export const TASK_STATUSES = [
  "ready",
  "in_progress",
  "prelabeled",
  "submitted",
  "accepted",
  "rejected",
] as const;

export type TaskStatus = (typeof TASK_STATUSES)[number];

