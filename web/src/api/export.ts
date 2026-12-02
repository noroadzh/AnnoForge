import { ApiError, apiFetch, getToken, setToken } from "./http";

export type AnnotationExport = {
  project_id: string;
  tasks: unknown[];
};

export function fetchAnnotationExport(projectId: string): Promise<AnnotationExport> {
  return apiFetch<AnnotationExport>(`/projects/${projectId}/export/annotations`);
}

export function fetchCocoExport(projectId: string): Promise<unknown> {
  return apiFetch<unknown>(`/projects/${projectId}/export/coco`);
}

export function fetchPreferencesExport(projectId: string): Promise<unknown> {
  return apiFetch<unknown>(`/projects/${projectId}/export/preferences`);
}

export function preferencesFilename(projectId: string): string {
  return `project-${projectId}-preferences.json`;
}

export function exportFilename(projectId: string): string {
  return `project-${projectId}-annotations.json`;
}

export function cocoFilename(projectId: string): string {
  return `project-${projectId}-coco.json`;
}

export function fetchYoloExport(projectId: string): Promise<unknown> {
  return apiFetch<unknown>(`/projects/${projectId}/export/yolo`);
}

export function yoloFilename(projectId: string): string {
  return `project-${projectId}-yolo.json`;
}

export function yoloZipFilename(projectId: string): string {
  return `project-${projectId}-yolo.zip`;
}

async function fetchZip(path: string): Promise<Blob> {
  const headers = new Headers();
  const token = getToken();
  if (token) headers.set("Authorization", `Bearer ${token}`);
  const response = await fetch(`/api/v1${path}`, { headers });
  if (response.status === 401) {
    setToken(null);
    throw new ApiError("UNAUTHORIZED", "Unauthorized", 401);
  }
  if (!response.ok) {
    const data = (await response.json().catch(() => ({}))) as {
      code?: string;
      message?: string;
    };
    throw new ApiError(
      data.code ?? "HTTP_ERROR",
      data.message ?? `Request failed (${response.status})`,
      response.status,
    );
  }
  return response.blob();
}

export function fetchYoloZip(projectId: string): Promise<Blob> {
  return fetchZip(`/projects/${projectId}/export/yolo.zip`);
}

export function vocZipFilename(projectId: string): string {
  return `project-${projectId}-voc.zip`;
}

export function fetchVocZip(projectId: string): Promise<Blob> {
  return fetchZip(`/projects/${projectId}/export/voc.zip`);
}

export function downloadBlob(filename: string, blob: Blob): void {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}

export function downloadJson(filename: string, data: unknown): void {
  const blob = new Blob([JSON.stringify(data, null, 2)], {
    type: "application/json",
  });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}
