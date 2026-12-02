import { apiFetch } from "./http";
import type { AnnotationListOut } from "../types/annotation";
import type { PreLabelJob } from "../types/prelabel";
import { DEFAULT_PRELABEL_MODEL } from "../types/prelabel";

export function createPrelabelJob(body: {
  projectId: string;
  taskIds: string[];
  model?: string;
  params?: Record<string, unknown>;
}): Promise<PreLabelJob> {
  return apiFetch<PreLabelJob>(`/projects/${body.projectId}/prelabel-jobs`, {
    method: "POST",
    body: JSON.stringify({
      model: body.model ?? DEFAULT_PRELABEL_MODEL,
      task_ids: body.taskIds,
      params: body.params ?? {},
    }),
  });
}

export function getPrelabelJob(jobId: string): Promise<PreLabelJob> {
  return apiFetch<PreLabelJob>(`/prelabel-jobs/${jobId}`);
}

export function retryPrelabelJob(jobId: string): Promise<PreLabelJob> {
  return apiFetch<PreLabelJob>(`/prelabel-jobs/${jobId}/retry`, {
    method: "POST",
  });
}

export function acceptPrelabel(
  taskId: string,
  annotationIds?: string[],
): Promise<AnnotationListOut> {
  return apiFetch<AnnotationListOut>(`/tasks/${taskId}/annotations/accept-prelabel`, {
    method: "POST",
    body: JSON.stringify(
      annotationIds ? { annotation_ids: annotationIds } : {},
    ),
  });
}

export function discardPrelabel(
  taskId: string,
  annotationIds?: string[],
): Promise<AnnotationListOut> {
  return apiFetch<AnnotationListOut>(`/tasks/${taskId}/annotations/discard-prelabel`, {
    method: "POST",
    body: JSON.stringify(
      annotationIds ? { annotation_ids: annotationIds } : {},
    ),
  });
}

export function buildCreatePrelabelBody(taskId: string, model = DEFAULT_PRELABEL_MODEL) {
  return {
    model,
    task_ids: [taskId],
    params: {},
  };
}
