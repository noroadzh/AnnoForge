import { create } from "zustand";
import * as tasksApi from "../api/tasks";
import type { Task } from "../types/task";

type TaskState = {
  items: Task[];
  error: string | null;
  loading: boolean;
  statusFilter: string;
  loadForProject: (projectId: string, status?: string) => Promise<void>;
  setStatusFilter: (status: string) => void;
  create: (
    projectId: string,
    body: {
      modality: string;
      media_key?: string;
      meta?: Record<string, unknown>;
    },
  ) => Promise<Task>;
  updateStatus: (taskId: string, status: string) => Promise<Task>;
  updateAssignee: (taskId: string, assigneeId: string | null) => Promise<Task>;
  clear: () => void;
};

export const useTaskStore = create<TaskState>((set, get) => ({
  items: [],
  error: null,
  loading: false,
  statusFilter: "",

  setStatusFilter(status) {
    set({ statusFilter: status });
  },

  async loadForProject(projectId, status) {
    const filter = status ?? get().statusFilter;
    set({ loading: true, error: null, statusFilter: filter });
    try {
      const items = await tasksApi.listTasks(projectId, filter || undefined);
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

  async updateStatus(taskId, status) {
    const task = await tasksApi.updateTaskStatus(taskId, status);
    set({
      items: get().items.map((t) => (t.id === taskId ? task : t)),
    });
    return task;
  },

  async updateAssignee(taskId, assigneeId) {
    const task = await tasksApi.updateTaskAssignee(taskId, assigneeId);
    set({
      items: get().items.map((t) => (t.id === taskId ? task : t)),
    });
    return task;
  },

  clear() {
    set({ items: [], error: null, statusFilter: "" });
  },
}));
