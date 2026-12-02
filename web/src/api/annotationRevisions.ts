import { apiFetch } from "./http";
import type { AnnotationListOut } from "../types/annotation";

export type AnnotationRevision = {
  id: string;
  task_id: string;
  version: number;
  actor_id: string;
  items_json: Array<Record<string, unknown>>;
  created_at: string;
};

export function listAnnotationRevisions(
  taskId: string,
  limit = 20,
): Promise<AnnotationRevision[]> {
  return apiFetch<AnnotationRevision[]>(
    `/tasks/${taskId}/annotation-revisions?limit=${limit}`,
  );
}

export function restoreAnnotationRevision(
  taskId: string,
  revisionId: string,
  version: number,
): Promise<AnnotationListOut> {
  return apiFetch<AnnotationListOut>(
    `/tasks/${taskId}/annotation-revisions/${revisionId}/restore`,
    {
      method: "POST",
      body: JSON.stringify({ version }),
    },
  );
}
