import { apiFetch } from "./http";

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
