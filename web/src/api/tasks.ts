import { apiFetch } from "./http";
import type { Task } from "../types/task";

export function buildListTasksPath(
  projectId: string,
  opts?: string | { status?: string; assigneeId?: string },
): string {
  const normalized =
    typeof opts === "string"
      ? opts
        ? { status: opts }
        : undefined
      : opts;
  const params = new URLSearchParams();
  if (normalized?.status) params.set("status", normalized.status);
  if (normalized?.assigneeId) params.set("assignee_id", normalized.assigneeId);
  const qs = params.toString();
  const base = `/projects/${projectId}/tasks`;
  return qs ? `${base}?${qs}` : base;
}

export function listTasks(
  projectId: string,
  statusOrOpts?: string | { status?: string; assigneeId?: string },
): Promise<Task[]> {
  return apiFetch<Task[]>(buildListTasksPath(projectId, statusOrOpts));
}

export function listMyTasks(status?: string): Promise<Task[]> {
  const qs = status ? `?status=${encodeURIComponent(status)}` : "";
  return apiFetch<Task[]>(`/me/tasks${qs}`);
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

export function updateTaskAssignee(
  taskId: string,
  assigneeId: string | null,
): Promise<Task> {
  return apiFetch<Task>(`/tasks/${taskId}`, {
    method: "PATCH",
    body: JSON.stringify({ assignee_id: assigneeId }),
  });
}
