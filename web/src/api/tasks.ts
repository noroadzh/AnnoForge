import { apiFetch } from "./http";
import type { Task } from "../types/task";

export function buildListTasksPath(projectId: string, status?: string): string {
  const base = `/projects/${projectId}/tasks`;
  if (!status) return base;
  return `${base}?status=${encodeURIComponent(status)}`;
}

export function listTasks(projectId: string, status?: string): Promise<Task[]> {
  return apiFetch<Task[]>(buildListTasksPath(projectId, status));
}

export function createTask(
  projectId: string,
  body: {
    modality: string;
    media_key?: string;
    meta?: Record<string, unknown>;
  },
): Promise<Task> {
  return apiFetch<Task>(`/projects/${projectId}/tasks`, {
    method: "POST",
    body: JSON.stringify({
      modality: body.modality,
      media_key: body.media_key ?? "",
      meta: body.meta ?? {},
    }),
  });
}

export function updateTaskStatus(taskId: string, status: string): Promise<Task> {
  return apiFetch<Task>(`/tasks/${taskId}`, {
    method: "PATCH",
    body: JSON.stringify({ status }),
  });
}
