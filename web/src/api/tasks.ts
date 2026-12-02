import { apiFetch } from "./http";
import type { Task } from "../types/task";

export function listTasks(projectId: string): Promise<Task[]> {
  return apiFetch<Task[]>(`/projects/${projectId}/tasks`);
}

export function createTask(
  projectId: string,
  body: { modality: string; media_key: string },
): Promise<Task> {
  return apiFetch<Task>(`/projects/${projectId}/tasks`, {
    method: "POST",
    body: JSON.stringify(body),
  });
}
