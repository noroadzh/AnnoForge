import { create } from "zustand";
import * as projectsApi from "../api/projects";
import type { Project } from "../types/project";

type ProjectState = {
  items: Project[];
  current: Project | null;
  error: string | null;
  loading: boolean;
  loadList: () => Promise<void>;
  loadOne: (id: string) => Promise<void>;
  create: (name: string, description?: string) => Promise<Project>;
  archive: (id: string) => Promise<void>;
  remove: (id: string) => Promise<void>;
  clearCurrent: () => void;
};

export const useProjectStore = create<ProjectState>((set, get) => ({
  items: [],
  current: null,
  error: null,
  loading: false,

  async loadList() {
    set({ loading: true, error: null });
    try {
      const items = await projectsApi.listProjects();
      set({ items, loading: false });
    } catch (e) {
      set({
        loading: false,
        error: e instanceof Error ? e.message : "Failed to load projects",
      });
    }
  },

  async loadOne(id) {
    set({ loading: true, error: null, current: null });
    try {
      const current = await projectsApi.getProject(id);
      set({ current, loading: false });
    } catch (e) {
      set({
        loading: false,
        error: e instanceof Error ? e.message : "Failed to load project",
      });
    }
  },

  async create(name, description = "") {
    const project = await projectsApi.createProject({ name, description });
    set({ items: [project, ...get().items] });
    return project;
  },

  async archive(id) {
    await projectsApi.archiveProject(id);
    set({
      items: get().items.filter((p) => p.id !== id),
      current: get().current?.id === id ? null : get().current,
    });
  },

  async remove(id) {
    await projectsApi.deleteProject(id);
    set({
      items: get().items.filter((p) => p.id !== id),
      current: get().current?.id === id ? null : get().current,
    });
  },

  clearCurrent() {
    set({ current: null, error: null });
  },
}));