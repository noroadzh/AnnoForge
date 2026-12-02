import { fetchTaskMediaBlob } from "../../api/media";

export const PLACEHOLDER_IMAGE = "/placeholder.svg";

export type ImageSourcePlan =
  | { kind: "url"; url: string }
  | { kind: "task-media"; taskId: string }
  | { kind: "placeholder" };

export function planImageSource(opts: {
  mediaKey: string;
  taskId: string;
  override?: string;
}): ImageSourcePlan {
  const trimmed = (opts.override ?? "").trim();
  if (trimmed) return { kind: "url", url: trimmed };
  if (/^https?:\/\//i.test(opts.mediaKey)) return { kind: "url", url: opts.mediaKey };
  if (opts.mediaKey) return { kind: "task-media", taskId: opts.taskId };
  return { kind: "placeholder" };
}

/** @deprecated use planImageSource + resolveBackdropUrl */
export function resolveImageUrl(mediaKey: string, override = ""): string {
  const plan = planImageSource({ mediaKey, taskId: "", override });
  if (plan.kind === "url") return plan.url;
  return PLACEHOLDER_IMAGE;
}

export type BackdropHandle = {
  url: string;
  /** Present when backdrop came from authenticated task media bytes. */
  blob?: Blob;
  revoke: () => void;
};

export async function resolveBackdropUrl(opts: {
  mediaKey: string;
  taskId: string;
  override?: string;
}): Promise<BackdropHandle> {
  const plan = planImageSource(opts);
  if (plan.kind === "url") {
    return { url: plan.url, revoke: () => undefined };
  }
  if (plan.kind === "task-media") {
    try {
      const blob = await fetchTaskMediaBlob(plan.taskId);
      const url = URL.createObjectURL(blob);
      return {
        url,
        blob,
        revoke: () => URL.revokeObjectURL(url),
      };
    } catch {
      return { url: PLACEHOLDER_IMAGE, revoke: () => undefined };
    }
  }
  return { url: PLACEHOLDER_IMAGE, revoke: () => undefined };
}
