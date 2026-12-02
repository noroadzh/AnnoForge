import { create } from "zustand";
import * as annotationsApi from "../api/annotations";
import { ApiError } from "../api/http";
import { fromApiItem, toPutItem } from "../features/annotation/ShapeSerializer";
import type { AnnotationDto } from "../types/annotation";

type AnnotationState = {
  taskId: string | null;
  version: number;
  items: AnnotationDto[];
  dirty: boolean;
  loading: boolean;
  saving: boolean;
  error: string | null;
  conflict: boolean;
  load: (taskId: string) => Promise<void>;
  setLocalItems: (items: AnnotationDto[]) => void;
  save: (items: AnnotationDto[]) => Promise<boolean>;
  clear: () => void;
};

export const useAnnotationStore = create<AnnotationState>((set, get) => ({
  taskId: null,
  version: 0,
  items: [],
  dirty: false,
  loading: false,
  saving: false,
  error: null,
  conflict: false,

  async load(taskId) {
    set({ loading: true, error: null, conflict: false, taskId });
    try {
      const data = await annotationsApi.getAnnotations(taskId);
      const items = data.items
        .map(fromApiItem)
        .filter((x): x is AnnotationDto => x !== null);
      set({
        version: data.version,
        items,
        dirty: false,
        loading: false,
      });
    } catch (e) {
      set({
        loading: false,
        error: e instanceof Error ? e.message : "Failed to load annotations",
      });
    }
  },

  setLocalItems(items) {
    set({ items, dirty: true, conflict: false });
  },

  async save(items) {
    const { taskId, version } = get();
    if (!taskId) return false;
    set({ saving: true, error: null, conflict: false });
    try {
      const data = await annotationsApi.putAnnotations(taskId, {
        version,
        items: items.map(toPutItem),
      });
      const next = data.items
        .map(fromApiItem)
        .filter((x): x is AnnotationDto => x !== null);
      set({
        version: data.version,
        items: next,
        dirty: false,
        saving: false,
        conflict: false,
      });
      return true;
    } catch (e) {
      const conflict = e instanceof ApiError && e.status === 409;
      set({
        saving: false,
        conflict,
        error: e instanceof Error ? e.message : "Save failed",
      });
      return false;
    }
  },

  clear() {
    set({
      taskId: null,
      version: 0,
      items: [],
      dirty: false,
      loading: false,
      saving: false,
      error: null,
      conflict: false,
    });
  },
}));
