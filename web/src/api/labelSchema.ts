import { apiFetch } from "./http";
import type { LabelItem, LabelSchema } from "../types/labelSchema";

export function getLabelSchema(projectId: string): Promise<LabelSchema> {
  return apiFetch<LabelSchema>(`/projects/${projectId}/label-schema`);
}

export function putLabelSchema(
  projectId: string,
  definition: Record<string, unknown>,
): Promise<LabelSchema> {
  return apiFetch<LabelSchema>(`/projects/${projectId}/label-schema`, {
    method: "PUT",
    body: JSON.stringify({ definition }),
  });
}

export function extractLabels(definition: Record<string, unknown>): LabelItem[] {
  const raw = definition.labels;
  if (!Array.isArray(raw)) return [];
  return raw
    .map((item) => {
      if (!item || typeof item !== "object") return null;
      const row = item as Record<string, unknown>;
      const id = typeof row.id === "string" ? row.id : "";
      const name = typeof row.name === "string" ? row.name : id;
      if (!id) return null;
      return { id, name };
    })
    .filter((x): x is LabelItem => x !== null);
}

export function mergeLabelsDefinition(
  existing: Record<string, unknown>,
  labels: LabelItem[],
): Record<string, unknown> {
  return { ...existing, labels };
}

export function extractAnnotationTypes(
  definition: Record<string, unknown>,
): string[] {
  const raw = definition.annotation_types;
  if (!Array.isArray(raw)) return [];
  return raw
    .map((item) => (typeof item === "string" ? item.trim() : ""))
    .filter((x) => x.length > 0);
}

export function mergeAnnotationTypesDefinition(
  existing: Record<string, unknown>,
  annotationTypes: string[],
): Record<string, unknown> {
  return { ...existing, annotation_types: annotationTypes };
}
