import { apiFetch } from "./http";

export type ProjectStats = {
  project_id: string;
  total: number;
  by_status: Record<string, number>;
  by_assignee: Array<{
    assignee_id: string | null;
    assignee_email: string | null;
    count: number;
  }>;
};

export function fetchProjectStats(projectId: string): Promise<ProjectStats> {
  return apiFetch<ProjectStats>(`/projects/${projectId}/stats`);
}
