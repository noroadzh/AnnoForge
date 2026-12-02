import { ApiError, getToken } from "./http";
import type { Task } from "../types/task";

async function parseError(response: Response): Promise<ApiError> {
  const data = (await response.json().catch(() => ({}))) as {
    code?: string;
    message?: string;
  };
  return new ApiError(
    data.code ?? "HTTP_ERROR",
    data.message ?? `Request failed (${response.status})`,
    response.status,
  );
}

export async function uploadProjectMedia(
  projectId: string,
  file: File,
  modality = "image",
): Promise<Task> {
  const headers = new Headers();
  const token = getToken();
  if (token) headers.set("Authorization", `Bearer ${token}`);
  const body = new FormData();
  body.append("file", file);
  body.append("modality", modality);
  const response = await fetch(`/api/v1/projects/${projectId}/media/upload`, {
    method: "POST",
    headers,
    body,
  });
  if (response.status === 401) {
    throw new ApiError("UNAUTHORIZED", "Unauthorized", 401);
  }
  if (!response.ok) throw await parseError(response);
  return (await response.json()) as Task;
}

export type MediaBatchResult = {
  ok: Task[];
  failed: { name: string; message: string }[];
};

export function modalityForUploadFile(file: File): string {
  if (file.type.startsWith("video/")) return "video";
  if (file.type.startsWith("audio/")) return "audio";
  return "image";
}

export async function uploadProjectMediaBatch(
  projectId: string,
  files: File[],
  upload: typeof uploadProjectMedia = uploadProjectMedia,
): Promise<MediaBatchResult> {
  const ok: Task[] = [];
  const failed: { name: string; message: string }[] = [];
  for (const file of files) {
    try {
      ok.push(await upload(projectId, file, modalityForUploadFile(file)));
    } catch (e) {
      failed.push({
        name: file.name || "unnamed",
        message: e instanceof Error ? e.message : "Upload failed",
      });
    }
  }
  return { ok, failed };
}

export async function fetchTaskMediaBlob(taskId: string): Promise<Blob> {
  const headers = new Headers();
  const token = getToken();
  if (token) headers.set("Authorization", `Bearer ${token}`);
  const response = await fetch(`/api/v1/tasks/${taskId}/media`, { headers });
  if (response.status === 401) {
    throw new ApiError("UNAUTHORIZED", "Unauthorized", 401);
  }
  if (!response.ok) throw await parseError(response);
  return response.blob();
}
