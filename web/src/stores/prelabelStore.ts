import { create } from "zustand";
import * as mlModelsApi from "../api/mlModels";
import * as prelabelApi from "../api/prelabel";
import {
  DEFAULT_PRELABEL_MODEL,
  FALLBACK_PRELABEL_MODELS,
  isTerminalJobStatus,
  type PreLabelJob,
  type PrelabelModel,
} from "../types/prelabel";

type PrelabelState = {
  job: PreLabelJob | null;
  running: boolean;
  error: string | null;
  models: PrelabelModel[];
  selectedModel: string;
  loadModels: () => Promise<void>;
  setSelectedModel: (name: string) => void;
  start: (
    projectId: string,
    taskIdOrIds: string | string[],
    params?: Record<string, unknown>,
  ) => Promise<PreLabelJob | null>;
  retry: () => Promise<PreLabelJob | null>;
  pollUntilDone: (
    jobId: string,
    opts?: { signal?: AbortSignal; intervalMs?: number },
  ) => Promise<PreLabelJob | null>;
  markFromEvent: (job: Partial<PreLabelJob> & { id: string; status: string }) => void;
  clear: () => void;
};

const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

export const usePrelabelStore = create<PrelabelState>((set, get) => ({
  job: null,
  running: false,
  error: null,
  models: [...FALLBACK_PRELABEL_MODELS],
  selectedModel: DEFAULT_PRELABEL_MODEL,

  async loadModels() {
    const models = await mlModelsApi.listMlModelsOrFallback();
    const selected = get().selectedModel;
    const names = models.map((m) => m.name);
    set({
      models,
      selectedModel: names.includes(selected) ? selected : (names[0] ?? DEFAULT_PRELABEL_MODEL),
    });
  },

  setSelectedModel(name) {
    set({ selectedModel: name });
  },

  async start(projectId, taskIdOrIds, params) {
    const taskIds = Array.isArray(taskIdOrIds) ? taskIdOrIds : [taskIdOrIds];
    if (!taskIds.length) {
      set({ running: false, error: "No tasks selected" });
      return null;
    }
    set({ running: true, error: null });
    try {
      const job = await prelabelApi.createPrelabelJob({
        projectId,
        taskIds,
        model: get().selectedModel,
        params: params ?? {},
      });
      set({ job, running: !isTerminalJobStatus(job.status) });
      if (job.status === "failed") {
        set({ error: job.error || "Prelabel failed" });
      }
      return job;
    } catch (e) {
      set({
        running: false,
        error: e instanceof Error ? e.message : "Failed to start prelabel",
      });
      return null;
    }
  },

  async retry() {
    const current = get().job;
    if (!current) return null;
    set({ running: true, error: null });
    try {
      const job = await prelabelApi.retryPrelabelJob(current.id);
      set({ job, running: !isTerminalJobStatus(job.status) });
      return job;
    } catch (e) {
      set({
        running: false,
        error: e instanceof Error ? e.message : "Failed to retry prelabel",
      });
      return null;
    }
  },

  async pollUntilDone(jobId, opts) {
    const signal = opts?.signal;
    const intervalMs = opts?.intervalMs ?? 1000;
    set({ running: true, error: null });
    try {
      while (!signal?.aborted) {
        const job = await prelabelApi.getPrelabelJob(jobId);
        set({ job });
        if (isTerminalJobStatus(job.status)) {
          set({
            running: false,
            error: job.status === "failed" ? job.error || "Prelabel failed" : null,
          });
          return job;
        }
        await sleep(intervalMs);
      }
      set({ running: false });
      return get().job;
    } catch (e) {
      set({
        running: false,
        error: e instanceof Error ? e.message : "Failed to poll prelabel job",
      });
      return null;
    }
  },

  markFromEvent(partial) {
    const current = get().job;
    if (current && current.id !== partial.id) {
      return;
    }
    const job: PreLabelJob = {
      id: partial.id,
      project_id: partial.project_id ?? current?.project_id ?? "",
      model: partial.model ?? current?.model ?? "",
      task_ids: partial.task_ids ?? current?.task_ids ?? [],
      status: partial.status,
      progress: partial.progress ?? (partial.status === "succeeded" ? 100 : current?.progress ?? 0),
      error: partial.error ?? current?.error ?? null,
    };
    set({
      job,
      running: !isTerminalJobStatus(job.status),
      error: job.status === "failed" ? job.error || "Prelabel failed" : get().error,
    });
  },

  clear() {
    set({
      job: null,
      running: false,
      error: null,
      models: [...FALLBACK_PRELABEL_MODELS],
      selectedModel: DEFAULT_PRELABEL_MODEL,
    });
  },
}));
