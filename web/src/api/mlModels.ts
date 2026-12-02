import { apiFetch } from "./http";
import { FALLBACK_PRELABEL_MODELS, type PrelabelModel } from "../types/prelabel";

export type MlModelsResponse = {
  models: PrelabelModel[];
};

export async function listMlModels(): Promise<PrelabelModel[]> {
  const data = await apiFetch<MlModelsResponse>("/ml/models");
  return data.models ?? [];
}

export async function listMlModelsOrFallback(): Promise<PrelabelModel[]> {
  try {
    const models = await listMlModels();
    if (models.length > 0) return models;
  } catch {
    // fall through
  }
  return [...FALLBACK_PRELABEL_MODELS];
}
