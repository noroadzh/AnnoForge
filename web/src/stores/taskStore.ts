import { create } from "zustand";
import * as tasksApi from "../api/tasks";
import type { Task } from "../types/task";

type TaskState = {
  items: Task[];
  error: string | null;
  loading: boolean;
  loadForProject: (projectId: string) => Promise<void>;
  create: (
    projectId: string,
    body: { modality: string; media_key: string },
  ) => Promise<Task>;
  clear: () => void;
};

export const useTaskStore = create<TaskState>((set, get) => ({
  items: [],
  error: null,
  loading: false,

  async loadForProject(projectId) {
    set({ loading: true, error: null });
    try {
      const items = await tasksApi.listTasks(projectId);
      set({ items, loading: false });
    } catch (e) {
      set({
        loading: false,
        error: e instanceof Error ? e.message : "Failed to load tasks",
      });
    }
  },

  async create(projectId, body) {
    const task = await tasksApi.createTask(projectId, body);
    set({ items: [task, ...get().items] });
    return task;
  },

  clear() {
    set({ items: [], error: null });
  },
}));
