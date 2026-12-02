export type PreLabelJob = {
  id: string;
  project_id: string;
  model: string;
  task_ids: string[];
  status: string;
  progress: number;
  error: string | null;
};

export type PrelabelModel = {
  name: string;
  modalities?: string[];
  mode?: string;
};

export const DEFAULT_PRELABEL_MODEL = "mock-detect";

export const FALLBACK_PRELABEL_MODELS: PrelabelModel[] = [
  { name: "mock-detect", modalities: ["image"] },
  { name: "yolo-detect", modalities: ["image"], mode: "stub" },
  { name: "sam-segment", modalities: ["image"], mode: "stub" },
  { name: "llm-preference", modalities: ["image", "text", "llm_preference"], mode: "stub" },
]

export function isTerminalJobStatus(status: string): boolean {
  return status === "succeeded" || status === "failed" || status === "cancelled";
}
