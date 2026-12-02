import { create } from "zustand";
import * as prelabelApi from "../api/prelabel";
import { isTerminalJobStatus, type PreLabelJob } from "../types/prelabel";

type PrelabelState = {
  job: PreLabelJob | null;
  running: boolean;
  error: string | null;
  start: (projectId: string, taskId: string) => Promise<PreLabelJob | null>;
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

  async start(projectId, taskId) {
    set({ running: true, error: null });
    try {
      const job = await prelabelApi.createPrelabelJob({
        projectId,
        taskIds: [taskId],
      });
      set({ job, running: !isTerminalJobStatus(job.status) });
      return job;
    } catch (e) {
      set({
        running: false,
        error: e instanceof Error ? e.message : "Failed to start prelabel",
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
          set({ running: false });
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

  markFromEvent( partial) {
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
      error: partial.error ?? null,
    };
    set({ job, running: !isTerminalJobStatus(job.status) });
  },

  clear() {
    set({ job: null, running: false, error: null });
  },
}));
