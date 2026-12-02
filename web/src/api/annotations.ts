import { apiFetch } from "./http";
import type { AnnotationListOut, AnnotationPutItem } from "../types/annotation";

export function getAnnotations(taskId: string): Promise<AnnotationListOut> {
  return apiFetch<AnnotationListOut>(`/tasks/${taskId}/annotations`);
}

export function putAnnotations(
  taskId: string,
  body: { version: number; items: AnnotationPutItem[] },
): Promise<AnnotationListOut> {
  return apiFetch<AnnotationListOut>(`/tasks/${taskId}/annotations`, {
    method: "PUT",
    body: JSON.stringify(body),
  });
}
