export type PreLabelJob = {
  id: string;
  project_id: string;
  model: string;
  task_ids: string[];
  status: string;
  progress: number;
  error: string | null;
};

export const DEFAULT_PRELABEL_MODEL = "mock-detect";

export function isTerminalJobStatus(status: string): boolean {
  return status === "succeeded" || status === "failed" || status === "cancelled";
}
