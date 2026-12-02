import { apiFetch } from "./http";

export type TaskLock = {
  task_id: string;
  locked_by: string | null;
  locked_until: string | null;
  holder_email: string | null;
  held_by_me: boolean;
};

export function getTaskLock(taskId: string): Promise<TaskLock> {
  return apiFetch<TaskLock>(`/tasks/${taskId}/lock`);
}

export function acquireTaskLock(taskId: string): Promise<TaskLock> {
  return apiFetch<TaskLock>(`/tasks/${taskId}/lock`, { method: "POST" });
}

export function heartbeatTaskLock(taskId: string): Promise<TaskLock> {
  return apiFetch<TaskLock>(`/tasks/${taskId}/lock/heartbeat`, { method: "POST" });
}

export function releaseTaskLock(taskId: string): Promise<TaskLock> {
  return apiFetch<TaskLock>(`/tasks/${taskId}/lock`, { method: "DELETE" });
}
