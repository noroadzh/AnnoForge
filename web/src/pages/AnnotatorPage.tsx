import {
  Alert,
  Button,
  Drawer,
  Input,
  Radio,
  Select,
  Slider,
  Space,
  Table,
  Typography,
  message,
} from "antd";
import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  listAnnotationRevisions,
  restoreAnnotationRevision,
  type AnnotationRevision,
} from "../api/annotationRevisions";
import {
  buildDiffOverlayItems,
  diffAnnotations,
  fromRevisionItem,
  nonGeometryDiffRows,
  type DiffBucket,
} from "../features/annotation/annotationDiff";
import { fromApiItem } from "../features/annotation/ShapeSerializer";
import {
  acquireTaskLock,
  heartbeatTaskLock,
  releaseTaskLock,
  type TaskLock,
} from "../api/locks";
import { acceptPrelabel, discardPrelabel } from "../api/prelabel";
import { getProject } from "../api/projects";
import { listTasks, updateTaskStatus } from "../api/tasks";
import { ApiError } from "../api/http";
import {
  CanvasController,
  type AnnotatorTool,
} from "../features/annotation/CanvasController";
import { isCandidateAnnotation } from "../features/annotation/candidates";
import { decodeImageBitmap } from "../features/annotation/imageDecode";
import { resolveBackdropUrl } from "../features/annotation/imageUrl";
import { isGeometryAnnType } from "../features/annotation/ShapeSerializer";
import { AudioAnnotator } from "../features/annotation/AudioAnnotator";
import { createDebouncer } from "../features/annotation/debounce";
import { PreferenceAnnotator } from "../features/annotation/PreferenceAnnotator";
import { readPreferenceMeta } from "../features/annotation/preferencePayload";
import { TextAnnotator } from "../features/annotation/TextAnnotator";
import {
  TIME_EPS_SEC,
  filterItemsNearTime,
  paintVideoFrameToCanvas,
  stampGeometryTime,
} from "../features/annotation/videoTime";
import {
  canvasToPngB64,
  clearMask,
  makeMaskAnnotation,
  paintDisk,
} from "../features/annotation/maskBrush";
import { VideoTimeline } from "../features/annotation/VideoTimeline";
import {
  formatSpanLabel,
  isVideoSpanItem,
  normalizeSpan,
  nudgeTime,
  type VideoSpanPayload,
} from "../features/annotation/videoSpan";
import { useProjectRole } from "../features/auth/useProjectRole";
import {
  formatPresenceLabel,
  presenceUsersFromEvent,
  type PresenceUser,
} from "../realtime/presence";
import { useProjectSocket } from "../realtime/useProjectSocket";
import type { ProjectEvent } from "../realtime/projectSocket";
import { useAnnotationStore } from "../stores/annotationStore";
import { usePrelabelStore } from "../stores/prelabelStore";
import type { Task } from "../types/task";

const AUTOSAVE_MS = 800;
const LOCK_HEARTBEAT_MS = 60_000;

export function AnnotatorPage() {
  const { projectId = "", taskId = "" } = useParams();
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const maskOverlayRef = useRef<HTMLCanvasElement | null>(null);
  const maskDrawingRef = useRef(false);
  const videoRef = useRef<HTMLVideoElement | null>(null);
  const controllerRef = useRef<CanvasController | null>(null);
  const labelRef = useRef("object");
  const pollAbortRef = useRef<AbortController | null>(null);
  const autosaveRef = useRef<ReturnType<typeof createDebouncer> | null>(null);
  const videoTimeRef = useRef(0);
  const holdLockRef = useRef(false);
  const { canAnnotate, loading: roleLoading } = useProjectRole(projectId);
  const [lockInfo, setLockInfo] = useState<TaskLock | null>(null);
  const [lockBlocked, setLockBlocked] = useState<string | null>(null);
  const [lockRetryNonce, setLockRetryNonce] = useState(0);
  const [historyOpen, setHistoryOpen] = useState(false);
  const [historyLoading, setHistoryLoading] = useState(false);
  const [historyRows, setHistoryRows] = useState<AnnotationRevision[]>([]);
  const [compareMode, setCompareMode] = useState(false);
  const [compareVersion, setCompareVersion] = useState<number | null>(null);
  const [compareBucket, setCompareBucket] = useState<DiffBucket | null>(null);
  const [onlineUsers, setOnlineUsers] = useState<PresenceUser[]>([]);
  const readOnly =
    (!roleLoading && !canAnnotate) || Boolean(lockBlocked) || compareMode;

  const version = useAnnotationStore((s) => s.version);
  const items = useAnnotationStore((s) => s.items);
  const dirty = useAnnotationStore((s) => s.dirty);
  const loading = useAnnotationStore((s) => s.loading);
  const saving = useAnnotationStore((s) => s.saving);
  const error = useAnnotationStore((s) => s.error);
  const conflict = useAnnotationStore((s) => s.conflict);
  const load = useAnnotationStore((s) => s.load);
  const save = useAnnotationStore((s) => s.save);
  const setLocalItems = useAnnotationStore((s) => s.setLocalItems);
  const clear = useAnnotationStore((s) => s.clear);

  const job = usePrelabelStore((s) => s.job);
  const prelabelRunning = usePrelabelStore((s) => s.running);
  const prelabelError = usePrelabelStore((s) => s.error);
  const prelabelModels = usePrelabelStore((s) => s.models);
  const selectedModel = usePrelabelStore((s) => s.selectedModel);
  const loadModels = usePrelabelStore((s) => s.loadModels);
  const setSelectedModel = usePrelabelStore((s) => s.setSelectedModel);
  const startPrelabel = usePrelabelStore((s) => s.start);
  const retryPrelabel = usePrelabelStore((s) => s.retry);
  const pollUntilDone = usePrelabelStore((s) => s.pollUntilDone);
  const markFromEvent = usePrelabelStore((s) => s.markFromEvent);
  const clearPrelabel = usePrelabelStore((s) => s.clear);

  const [task, setTask] = useState<Task | null>(null);
  const [projectName, setProjectName] = useState("");
  const [labelId, setLabelId] = useState("object");
  const [imageOverride, setImageOverride] = useState("");
  const [tool, setTool] = useState<AnnotatorTool>("bbox");
  const [brushRadius, setBrushRadius] = useState(12);
  const [taskError, setTaskError] = useState<string | null>(null);
  const [accepting, setAccepting] = useState(false);
  const [discarding, setDiscarding] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [videoUrl, setVideoUrl] = useState<string | null>(null);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [spanStart, setSpanStart] = useState<number | null>(null);

  labelRef.current = labelId;
  videoTimeRef.current = currentTime;

  const candidateCount = items.filter(isCandidateAnnotation).length;

  const onSocketEvent = useCallback(
    (event: ProjectEvent) => {
      if (event.type === "prelabel.progress") {
        markFromEvent({
          id: String(event.job_id),
          status: String(event.status ?? "running"),
          progress:
            typeof event.progress === "number" ? event.progress : undefined,
        });
        return;
      }
      if (event.type === "prelabel.done") {
        markFromEvent({
          id: String(event.job_id),
          status: String(event.status),
          progress: event.status === "succeeded" ? 100 : undefined,
        });
        message.info(`Prelabel ${String(event.status)}`);
        void load(taskId);
        return;
      }
      if (event.type === "annotation.updated") {
        message.info("Annotations updated");
        if (String(event.task_id) === taskId) {
          void load(taskId);
        }
        return;
      }
      const presence = presenceUsersFromEvent(event);
      if (presence) {
        setOnlineUsers(presence);
        return;
      }
      if (event.type === "task.lock" && String(event.task_id) === taskId) {
        const held = Boolean(event.held);
        const lockedBy = event.locked_by ? String(event.locked_by) : null;
        const holderEmail =
          typeof event.holder_email === "string" ? event.holder_email : null;
        if (!held && holdLockRef.current) {
          holdLockRef.current = false;
          setLockInfo(null);
          setLockBlocked("Lock was released by an admin (or expired remotely)");
          message.warning("Your task lock was released remotely");
          return;
        }
        if (held && !holdLockRef.current) {
          setLockBlocked(
            holderEmail
              ? `Task locked by ${holderEmail}`
              : lockedBy
                ? `Task locked by ${lockedBy}`
                : "Task locked by another annotator",
          );
          setLockInfo(null);
          return;
        }
        if (!held && !holdLockRef.current) {
          setLockRetryNonce((n) => n + 1);
        }
      }
    },
    [load, markFromEvent, taskId],
  );

  useProjectSocket(projectId, onSocketEvent, Boolean(projectId && taskId));

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const [project, tasks] = await Promise.all([
          getProject(projectId),
          listTasks(projectId),
        ]);
        if (cancelled) return;
        setProjectName(project.name);
        const found = tasks.find((t) => t.id === taskId) ?? null;
        if (!found) {
          setTaskError("Task not found in this project");
          return;
        }
        setTask(found);
      } catch (e) {
        if (!cancelled) {
          setTaskError(e instanceof Error ? e.message : "Failed to load task");
        }
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [projectId, taskId]);

  useEffect(() => {
    if (!taskId || roleLoading || !canAnnotate) {
      holdLockRef.current = false;
      setLockBlocked(null);
      setLockInfo(null);
      return;
    }
    let cancelled = false;
    let timer: ReturnType<typeof setInterval> | null = null;

    (async () => {
      try {
        const lock = await acquireTaskLock(taskId);
        if (cancelled) {
          void releaseTaskLock(taskId).catch(() => undefined);
          return;
        }
        holdLockRef.current = true;
        setLockInfo(lock);
        setLockBlocked(null);
        timer = setInterval(() => {
          void heartbeatTaskLock(taskId)
            .then((next) => {
              if (!cancelled) setLockInfo(next);
            })
            .catch((e) => {
              if (cancelled) return;
              holdLockRef.current = false;
              setLockBlocked(
                e instanceof ApiError ? e.message : "Lost task lock",
              );
            });
        }, LOCK_HEARTBEAT_MS);
      } catch (e) {
        if (cancelled) return;
        holdLockRef.current = false;
        setLockBlocked(
          e instanceof ApiError ? e.message : "Could not acquire task lock",
        );
      }
    })();

    return () => {
      cancelled = true;
      if (timer) clearInterval(timer);
      if (holdLockRef.current) {
        holdLockRef.current = false;
        void releaseTaskLock(taskId).catch(() => undefined);
      }
    };
  }, [taskId, canAnnotate, roleLoading, lockRetryNonce]);

  useEffect(() => {
    void load(taskId);
    void loadModels();
    return () => {
      clear();
      clearPrelabel();
      pollAbortRef.current?.abort();
    };
  }, [taskId, load, loadModels, clear, clearPrelabel]);

  useEffect(() => {
    if (
      !task ||
      task.modality === "text" ||
      task.modality === "llm_preference" ||
      task.modality === "audio"
    ) {
      if (task?.modality === "audio") {
        let cancelled = false;
        let revoke: () => void = () => {};
        void (async () => {
          const backdrop = await resolveBackdropUrl({
            mediaKey: task.media_key,
            taskId: task.id,
            override: imageOverride,
          });
          if (cancelled) {
            backdrop.revoke();
            return;
          }
          revoke = backdrop.revoke;
          setVideoUrl(backdrop.url);
        })();
        return () => {
          cancelled = true;
          revoke();
          setVideoUrl(null);
        };
      }
      return;
    }
    if (!canvasRef.current) return;
    const isVideo = task.modality === "video";
    let cancelled = false;
    let revoke: () => void = () => {};
    const controller = new CanvasController(canvasRef.current, {
      getLabelId: () => labelRef.current,
      onChange: () => {
        const storeItems = useAnnotationStore.getState().items;
        if (isVideo) {
          const t = videoTimeRef.current;
          const geometry = stampGeometryTime(controller.exportItems(), t);
          const kept = storeItems.filter((i) => {
            if (!isGeometryAnnType(i.ann_type)) return true;
            const pt = (i.payload as { t?: unknown }).t;
            if (typeof pt !== "number") return false;
            return Math.abs(pt - t) > TIME_EPS_SEC;
          });
          setLocalItems([...kept, ...geometry]);
          return;
        }
        const geometry = controller.exportItems();
        const opaque = storeItems.filter((i) => !isGeometryAnnType(i.ann_type));
        setLocalItems([...geometry, ...opaque]);
      },
    });
    controllerRef.current = controller;
    void (async () => {
      const backdrop = await resolveBackdropUrl({
        mediaKey: task.media_key,
        taskId: task.id,
        override: imageOverride,
      });
      if (cancelled) {
        backdrop.revoke();
        return;
      }
      revoke = backdrop.revoke;
      if (isVideo) {
        setVideoUrl(backdrop.url);
        controller.loadFromItems(
          filterItemsNearTime(useAnnotationStore.getState().items, videoTimeRef.current),
        );
        controller.setTool(tool);
        return;
      }
      setVideoUrl(null);
      try {
        if (backdrop.blob) {
          const bitmap = await decodeImageBitmap(backdrop.blob);
          if (cancelled) {
            bitmap.close();
            return;
          }
          await controller.setBackgroundImage(bitmap);
        } else {
          await controller.setBackgroundImage(backdrop.url);
        }
      } catch {
        if (cancelled) return;
        await controller.setBackgroundImage(backdrop.url);
      }
      if (cancelled) return;
      controller.fitToView();
      controller.loadFromItems(useAnnotationStore.getState().items);
      controller.setTool(tool);
    })();
    return () => {
      cancelled = true;
      revoke();
      setVideoUrl(null);
      controller.dispose();
      controllerRef.current = null;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [task, imageOverride, setLocalItems]);

  useEffect(() => {
    const c = controllerRef.current;
    if (!c || loading || compareMode) return;
    if (task?.modality === "video") {
      c.loadFromItems(filterItemsNearTime(items, currentTime));
      return;
    }
    c.loadFromItems(items);
  }, [items, loading, task?.modality, currentTime, compareMode]);

  useEffect(() => {
    if (task?.modality !== "video") return;
    const video = videoRef.current;
    const controller = controllerRef.current;
    if (!video || !controller) return;
    let cancelled = false;
    void (async () => {
      try {
        await paintVideoFrameToCanvas(video, controller);
        if (!cancelled) {
          controller.loadFromItems(filterItemsNearTime(items, currentTime));
        }
      } catch {
        /* ignore paint failures while seeking */
      }
    })();
    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentTime, task?.modality, videoUrl]);

  useEffect(() => {
    if (readOnly) {
      setTool("pan");
      controllerRef.current?.setTool("pan");
      return;
    }
    controllerRef.current?.setTool(tool);
  }, [tool, readOnly]);

  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (readOnly) return;
      if (e.key === "Delete" || e.key === "Backspace") {
        const tag = (e.target as HTMLElement)?.tagName;
        if (tag === "INPUT" || tag === "TEXTAREA") return;
        controllerRef.current?.deleteActive();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [readOnly]);

  async function onSave(opts?: { quiet?: boolean }): Promise<boolean> {
    const quiet = opts?.quiet ?? false;
    let toSave = useAnnotationStore.getState().items;
    if (task?.modality === "video") {
      const t = videoTimeRef.current;
      const fromCanvas = stampGeometryTime(
        controllerRef.current?.exportItems() ?? [],
        t,
      );
      const kept = toSave.filter((i) => {
        if (!isGeometryAnnType(i.ann_type)) return true;
        const pt = (i.payload as { t?: unknown }).t;
        if (typeof pt !== "number") return false;
        return Math.abs(pt - t) > TIME_EPS_SEC;
      });
      toSave = [...kept, ...fromCanvas];
    } else if (
      task?.modality !== "text" &&
      task?.modality !== "llm_preference" &&
      task?.modality !== "audio"
    ) {
      toSave = [
        ...(controllerRef.current?.exportItems() ??
          toSave.filter((i) => isGeometryAnnType(i.ann_type))),
        ...toSave.filter((i) => !isGeometryAnnType(i.ann_type)),
      ];
    }
    const ok = await save(toSave);
    if (ok) {
      if (!quiet) message.success("Saved");
      return true;
    }
    if (useAnnotationStore.getState().conflict) {
      message.error("Version conflict — reload and retry");
    } else {
      message.error(useAnnotationStore.getState().error ?? "Save failed");
    }
    return false;
  }

  useEffect(() => {
    autosaveRef.current = createDebouncer(() => {
      void onSave({ quiet: true });
    }, AUTOSAVE_MS);
    return () => autosaveRef.current?.cancel();
    // Recreate only when task identity changes; onSave reads latest via refs/store.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [taskId, task?.modality]);

  useEffect(() => {
    if (readOnly || !dirty || loading || saving || conflict) {
      autosaveRef.current?.cancel();
      return;
    }
    autosaveRef.current?.schedule();
  }, [dirty, items, readOnly, loading, saving, conflict]);

  const textBody =
    typeof task?.meta_json?.text === "string" ? (task.meta_json.text as string) : "";
  const isTextTask = task?.modality === "text";
  const isPrefTask = task?.modality === "llm_preference";
  const isVideoTask = task?.modality === "video";
  const isAudioTask = task?.modality === "audio";
  const isImageTask =
    Boolean(task) && !isTextTask && !isPrefTask && !isVideoTask && !isAudioTask;
  const maskMode = tool === "mask" && !readOnly && isImageTask;
  const prefMeta = readPreferenceMeta(task?.meta_json);

  useEffect(() => {
    if (!maskMode) return;
    const overlay = maskOverlayRef.current;
    if (!overlay) return;
    const size = controllerRef.current?.getImageSize() ?? { w: 800, h: 600 };
    if (overlay.width !== size.w || overlay.height !== size.h) {
      overlay.width = size.w;
      overlay.height = size.h;
    }
    const fabricEl = canvasRef.current;
    const container = fabricEl?.parentElement;
    if (container) {
      overlay.style.width = `${container.clientWidth}px`;
      overlay.style.height = `${container.clientHeight}px`;
      overlay.style.left = `${container.offsetLeft}px`;
      overlay.style.top = `${container.offsetTop}px`;
    }
  }, [maskMode, task, imageOverride]);

  function paintMaskAt(e: { clientX: number; clientY: number }) {
    const canvas = maskOverlayRef.current;
    const ctx = canvas?.getContext("2d");
    if (!canvas || !ctx) return;
    const rect = canvas.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    const x = ((e.clientX - rect.left) / rect.width) * canvas.width;
    const y = ((e.clientY - rect.top) / rect.height) * canvas.height;
    paintDisk(ctx, x, y, brushRadius);
  }

  useEffect(() => {
    if (!isVideoTask) return;
    function onKey(e: KeyboardEvent) {
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      const target = e.target as HTMLElement | null;
      const tag = target?.tagName?.toLowerCase();
      if (tag === "input" || tag === "textarea" || target?.isContentEditable) return;
      e.preventDefault();
      const dir = e.key === "ArrowRight" ? 1 : -1;
      setCurrentTime((prev) => {
        const next = nudgeTime(prev, dir, duration);
        if (videoRef.current) videoRef.current.currentTime = next;
        return next;
      });
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [isVideoTask, duration]);

  async function onReload() {
    await load(taskId);
    message.info("Reloaded annotations");
  }

  async function runPrelabelJob(params?: Record<string, unknown>) {
    pollAbortRef.current?.abort();
    const started = await startPrelabel(projectId, taskId, params);
    if (!started) {
      message.error(usePrelabelStore.getState().error ?? "Prelabel failed to start");
      return;
    }
    message.success("Prelabel job started");
    if (started.status === "succeeded") {
      await load(taskId);
      return;
    }
    const ac = new AbortController();
    pollAbortRef.current = ac;
    const done = await pollUntilDone(started.id, { signal: ac.signal });
    if (done?.status === "succeeded") {
      message.success("Prelabel finished");
      await load(taskId);
    } else if (done?.status === "failed") {
      message.error(done.error || "Prelabel failed");
    }
  }

  async function onRunPrelabel() {
    const params =
      task?.modality === "video"
        ? { times: [Number(currentTime) || 0] }
        : undefined;
    await runPrelabelJob(params);
  }

  async function onSamplePrelabel() {
    await runPrelabelJob({ interval_sec: 2, max_frames: 10, t_start: 0 });
  }

  async function onRetryPrelabel() {
    pollAbortRef.current?.abort();
    const started = await retryPrelabel();
    if (!started) {
      message.error(usePrelabelStore.getState().error ?? "Retry failed");
      return;
    }
    message.success("Prelabel retry started");
    if (started.status === "succeeded") {
      await load(taskId);
      return;
    }
    const ac = new AbortController();
    pollAbortRef.current = ac;
    const done = await pollUntilDone(started.id, { signal: ac.signal });
    if (done?.status === "succeeded") {
      message.success("Prelabel finished");
      await load(taskId);
    } else if (done?.status === "failed") {
      message.error(done.error || "Prelabel failed");
    }
  }

  async function onAcceptPrelabel() {
    setAccepting(true);
    try {
      await acceptPrelabel(taskId);
      message.success("Candidates accepted");
      await load(taskId);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Accept failed");
    } finally {
      setAccepting(false);
    }
  }

  async function onDiscardPrelabel() {
    setDiscarding(true);
    try {
      await discardPrelabel(taskId);
      message.success("Candidates discarded");
      await load(taskId);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Discard failed");
    } finally {
      setDiscarding(false);
    }
  }

  async function onOpenHistory() {
    setHistoryOpen(true);
    setHistoryLoading(true);
    try {
      setHistoryRows(await listAnnotationRevisions(taskId));
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Failed to load history");
    } finally {
      setHistoryLoading(false);
    }
  }

  function onExitCompare() {
    setCompareMode(false);
    setCompareVersion(null);
    setCompareBucket(null);
    const c = controllerRef.current;
    if (!c) return;
    const current = useAnnotationStore.getState().items;
    if (task?.modality === "video") {
      c.loadFromItems(filterItemsNearTime(current, currentTime));
    } else {
      c.loadFromItems(current);
    }
    if (!roleLoading && canAnnotate && !lockBlocked) {
      c.setTool(tool);
    } else {
      c.setTool("pan");
    }
  }

  function onCompareRevision(row: AnnotationRevision) {
    const revisionItems = row.items_json
      .map(fromRevisionItem)
      .filter((x): x is NonNullable<typeof x> => x !== null);
    if (revisionItems.length === 0 && row.items_json.length > 0) {
      message.warning("Revision items could not be parsed");
      return;
    }
    const current = useAnnotationStore.getState().items;
    const bucket = diffAnnotations(revisionItems, current);
    const curMap = new Map(
      current.filter((x) => x.id).map((x) => [x.id as string, x]),
    );
    const overlay = buildDiffOverlayItems(bucket, curMap);
    setCompareBucket(bucket);
    setCompareVersion(row.version);
    setCompareMode(true);
    setHistoryOpen(false);
    controllerRef.current?.loadDiffOverlay(overlay);
    message.info(`Comparing revision v${row.version} vs current`);
  }

  async function onRestoreRevision(revisionId: string) {
    if ((!roleLoading && !canAnnotate) || Boolean(lockBlocked)) return;
    if (compareMode) onExitCompare();
    try {
      const data = await restoreAnnotationRevision(taskId, revisionId, version);
      const nextItems = data.items
        .map(fromApiItem)
        .filter((x): x is NonNullable<typeof x> => x !== null);
      useAnnotationStore.setState({
        version: data.version,
        items: nextItems,
        dirty: false,
        conflict: false,
      });
      setHistoryRows(await listAnnotationRevisions(taskId));
      message.success(`Restored to revision; now version ${data.version}`);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Restore failed");
    }
  }

  async function onSubmitTask() {
    if (readOnly || submitting) return;
    setSubmitting(true);
    try {
      if (dirty) {
        const ok = await onSave({ quiet: true });
        if (!ok) {
          message.error("Save failed; cannot submit");
          return;
        }
      }
      const updated = await updateTaskStatus(taskId, "submitted");
      setTask(updated);
      message.success("Task submitted");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Submit failed");
    } finally {
      setSubmitting(false);
    }
  }

  if (taskError) {
    return (
      <Space direction="vertical">
        <Link to={`/projects/${projectId}`}>← Project</Link>
        <Alert type="error" message={taskError} showIcon />
      </Space>
    );
  }

  return (
    <Space direction="vertical" size="middle" style={{ width: "100%" }}>
      <Space style={{ width: "100%", justifyContent: "space-between" }}>
        <div>
          <Link to={`/projects/${projectId}`}>← {projectName || "Project"}</Link>
          <Typography.Title level={4} style={{ margin: "8px 0 0" }}>
            Annotate task {taskId.slice(0, 8)}…
          </Typography.Title>
          <Typography.Text type="secondary">
            version {version}
            {task ? ` · status: ${task.status}` : ""}
            {dirty ? " · unsaved" : ""}
            {task ? ` · media_key: ${task.media_key || "(empty)"}` : ""}
            {candidateCount ? ` · candidates: ${candidateCount}` : ""}
          </Typography.Text>
        </div>
        <Space>
          {compareMode ? (
            <Button type="primary" danger onClick={onExitCompare}>
              Exit compare
              {compareVersion != null ? ` (v${compareVersion})` : ""}
            </Button>
          ) : null}
          <Button onClick={() => void onOpenHistory()}>History</Button>
          <Button
            onClick={() => void onReload()}
            disabled={loading || saving || compareMode}
          >
            Reload
          </Button>
          {!readOnly ? (
            <Button type="primary" loading={saving} onClick={() => void onSave()}>
              Save
            </Button>
          ) : null}
          {!readOnly ? (
            <Button
              loading={submitting}
              disabled={
                loading ||
                saving ||
                conflict ||
                task?.status === "submitted" ||
                task?.status === "accepted"
              }
              onClick={() => void onSubmitTask()}
            >
              Submit
            </Button>
          ) : null}
        </Space>
      </Space>

      <Typography.Text type="secondary">
        {formatPresenceLabel(onlineUsers)}
      </Typography.Text>
      {lockBlocked ? (
        <Alert
          type="warning"
          showIcon
          message="Task locked by another annotator"
          description={lockBlocked}
        />
      ) : null}
      {lockInfo?.held_by_me ? (
        <Typography.Text type="secondary">
          Soft lock held by you ({lockInfo.holder_email ?? "me"}) until{" "}
          {lockInfo.locked_until ?? "—"}
        </Typography.Text>
      ) : null}
      {readOnly && !lockBlocked ? (
        <Alert type="info" showIcon message="Read-only (viewer role)" />
      ) : null}
      {conflict ? (
        <Alert
          type="warning"
          showIcon
          message="Version conflict"
          description="Someone else saved first. Reload annotations, then save again."
          action={
            <Button size="small" onClick={() => void onReload()}>
              Reload
            </Button>
          }
        />
      ) : null}
      {error && !conflict ? <Alert type="error" message={error} showIcon /> : null}
      {prelabelError ? <Alert type="error" message={prelabelError} showIcon /> : null}

      {isTextTask ? (
        <Space align="start" size="large" wrap>
          <TextAnnotator
            text={textBody}
            items={items}
            labelId={labelId}
            onChange={setLocalItems}
            readOnly={readOnly}
          />
          <Space direction="vertical" style={{ width: 280 }}>
            {!readOnly ? (
              <>
                <Typography.Text strong>Current label_id</Typography.Text>
                <Input value={labelId} onChange={(e) => setLabelId(e.target.value)} />
              </>
            ) : null}
            <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
              Text tasks use classification and character spans. Save persists via the
              annotations API.
            </Typography.Paragraph>
          </Space>
        </Space>
      ) : isPrefTask ? (
        <PreferenceAnnotator
          meta={prefMeta}
          rawMeta={task?.meta_json}
          items={items}
          onChange={setLocalItems}
          readOnly={readOnly}
        />
      ) : isAudioTask ? (
        <Space align="start" size="large" wrap>
          <AudioAnnotator
            mediaUrl={videoUrl}
            items={items}
            labelId={labelId}
            onChange={setLocalItems}
            readOnly={readOnly}
          />
          {!readOnly ? (
            <Space direction="vertical" style={{ width: 240 }}>
              <Typography.Text strong>Current label_id</Typography.Text>
              <Input value={labelId} onChange={(e) => setLabelId(e.target.value)} />
            </Space>
          ) : null}
        </Space>
      ) : (
        <Space align="start" size="large" wrap>
          <Space direction="vertical" size="small">
            {isVideoTask ? (
              <>
                <video
                  ref={videoRef}
                  src={videoUrl ?? undefined}
                  controls
                  style={{ maxWidth: 640, background: "#000" }}
                  onLoadedMetadata={(e) => {
                    const v = e.currentTarget;
                    setDuration(Number.isFinite(v.duration) ? v.duration : 0);
                    setCurrentTime(v.currentTime || 0);
                  }}
                  onSeeked={(e) => setCurrentTime(e.currentTarget.currentTime)}
                  onTimeUpdate={(e) => {
                    if (!e.currentTarget.paused) {
                      setCurrentTime(e.currentTarget.currentTime);
                    }
                  }}
                />
                <Slider
                  min={0}
                  max={Math.max(duration, 0.01)}
                  step={0.01}
                  value={currentTime}
                  onChange={(value) => {
                    const t = Array.isArray(value) ? value[0] : value;
                    setCurrentTime(t);
                    if (videoRef.current) videoRef.current.currentTime = t;
                  }}
                  tooltip={{ formatter: (v) => `${(v ?? 0).toFixed(2)}s` }}
                />
                <VideoTimeline
                  duration={duration}
                  currentTime={currentTime}
                  items={items}
                  readOnly={readOnly}
                  onSeek={(t) => {
                    setCurrentTime(t);
                    if (videoRef.current) videoRef.current.currentTime = t;
                  }}
                  onChangeSpan={(item, next: VideoSpanPayload) => {
                    setLocalItems(
                      items.map((x) =>
                        x === item ? { ...x, payload: { ...x.payload, ...next } } : x,
                      ),
                    );
                  }}
                />
                <Typography.Text type="secondary">
                  Frame time {currentTime.toFixed(2)}s / {duration.toFixed(2)}s — ←/→ step
                  1/30s; drag spans on the timeline. Draw on the canvas for this timestamp.
                </Typography.Text>
                {!readOnly ? (
                  <Space wrap>
                    <Button
                      size="small"
                      onClick={() => setSpanStart(currentTime)}
                    >
                      Mark span start ({currentTime.toFixed(2)}s)
                    </Button>
                    <Button
                      size="small"
                      type="primary"
                      disabled={spanStart == null}
                      onClick={() => {
                        if (spanStart == null) return;
                        const span = normalizeSpan(spanStart, currentTime);
                        if (!span) {
                          message.error("Span needs a non-zero duration");
                          return;
                        }
                        setLocalItems([
                          ...items,
                          {
                            label_id: labelId,
                            ann_type: "video_span",
                            payload: span,
                            source: "human",
                            status: "draft",
                          },
                        ]);
                        setSpanStart(null);
                        message.success("Video span added");
                      }}
                    >
                      Add span to {currentTime.toFixed(2)}s
                    </Button>
                    {spanStart != null ? (
                      <Typography.Text type="secondary">
                        Start marked at {spanStart.toFixed(2)}s
                      </Typography.Text>
                    ) : null}
                  </Space>
                ) : null}
                <Space direction="vertical" size={0} style={{ width: "100%" }}>
                  {items.filter(isVideoSpanItem).map((item, index) => {
                    const payload = item.payload as {
                      t_start?: number;
                      t_end?: number;
                    };
                    const span =
                      typeof payload.t_start === "number" &&
                      typeof payload.t_end === "number"
                        ? { t_start: payload.t_start, t_end: payload.t_end }
                        : null;
                    return (
                      <Typography.Text key={item.id ?? `span-${index}`} type="secondary">
                        [{item.label_id}]{" "}
                        {span ? formatSpanLabel(span) : "invalid span"}
                        {!readOnly ? (
                          <>
                            {" "}
                            <Button
                              type="link"
                              size="small"
                              danger
                              onClick={() =>
                                setLocalItems(items.filter((x) => x !== item))
                              }
                            >
                              Remove
                            </Button>
                          </>
                        ) : null}
                      </Typography.Text>
                    );
                  })}
                </Space>
              </>
            ) : null}
            <div
              style={{
                position: "relative",
                overflow: "auto",
                border: "1px solid #d9d9d9",
                background: "#fff",
              }}
            >
              <canvas ref={canvasRef} />
              {maskMode ? (
                <canvas
                  ref={maskOverlayRef}
                  style={{
                    position: "absolute",
                    left: 0,
                    top: 0,
                    zIndex: 5,
                    opacity: 0.45,
                    cursor: "crosshair",
                    touchAction: "none",
                  }}
                  onPointerDown={(e) => {
                    maskDrawingRef.current = true;
                    e.currentTarget.setPointerCapture(e.pointerId);
                    paintMaskAt(e);
                  }}
                  onPointerMove={(e) => {
                    if (!maskDrawingRef.current) return;
                    paintMaskAt(e);
                  }}
                  onPointerUp={() => {
                    maskDrawingRef.current = false;
                  }}
                  onPointerCancel={() => {
                    maskDrawingRef.current = false;
                  }}
                />
              ) : null}
            </div>
          </Space>
          <Space direction="vertical" style={{ width: 280 }}>
            <Typography.Text strong>Tool</Typography.Text>
            <Radio.Group
              value={tool}
              onChange={(e) => setTool(e.target.value)}
              optionType="button"
              options={
                readOnly
                  ? [
                      { label: "Select", value: "select" },
                      { label: "Pan", value: "pan" },
                    ]
                  : [
                      { label: "BBox", value: "bbox" },
                      { label: "Polygon", value: "polygon" },
                      { label: "Segment", value: "segmentation" },
                      ...(isImageTask ? [{ label: "Mask", value: "mask" as const }] : []),
                      { label: "Select", value: "select" },
                      { label: "Pan", value: "pan" },
                    ]
              }
            />
            <Button onClick={() => controllerRef.current?.fitToView()}>Fit</Button>
            <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
              Polygon/Segment: click vertices, double-click or Enter to close, Esc to
              cancel. Segment remains polygon-approx. Mask brush draws on the image
              overlay; PNG upload remains available. Wheel zooms; Pan tool drags the
              view.
            </Typography.Paragraph>
            {!readOnly && isImageTask ? (
              <Space direction="vertical" size="small" style={{ width: "100%" }}>
                <Typography.Text strong>Mask brush</Typography.Text>
                <Typography.Text type="secondary">
                  Select the Mask tool, paint on the image, then Commit. Brush size:{" "}
                  {brushRadius}px
                </Typography.Text>
                <Slider
                  min={2}
                  max={64}
                  value={brushRadius}
                  onChange={(value) =>
                    setBrushRadius(Array.isArray(value) ? value[0] : value)
                  }
                />
                <Space wrap>
                  <Button
                    disabled={!maskMode}
                    onClick={() => {
                      const canvas = maskOverlayRef.current;
                      const ctx = canvas?.getContext("2d");
                      if (!canvas || !ctx) return;
                      clearMask(ctx, canvas.width, canvas.height);
                    }}
                  >
                    Clear
                  </Button>
                  <Button
                    type="primary"
                    disabled={!maskMode}
                    onClick={() => {
                      const canvas = maskOverlayRef.current;
                      if (!canvas) return;
                      setLocalItems([
                        ...items,
                        makeMaskAnnotation(labelId, {
                          width: canvas.width,
                          height: canvas.height,
                          png_b64: canvasToPngB64(canvas),
                        }),
                      ]);
                      message.success("Mask annotation added");
                    }}
                  >
                    Commit mask
                  </Button>
                </Space>
                <Typography.Text type="secondary">Or upload PNG</Typography.Text>
                <input
                  type="file"
                  accept="image/png"
                  onChange={(e) => {
                    const file = e.target.files?.[0];
                    e.target.value = "";
                    if (!file) return;
                    const reader = new FileReader();
                    reader.onload = () => {
                      const dataUrl = String(reader.result || "");
                      const img = new Image();
                      img.onload = () => {
                        const c = document.createElement("canvas");
                        c.width = img.naturalWidth || img.width;
                        c.height = img.naturalHeight || img.height;
                        const ctx = c.getContext("2d");
                        if (!ctx) return;
                        ctx.drawImage(img, 0, 0);
                        setLocalItems([
                          ...items,
                          makeMaskAnnotation(labelId, {
                            width: c.width,
                            height: c.height,
                            png_b64: canvasToPngB64(c),
                          }),
                        ]);
                        message.success("Mask annotation added");
                      };
                      img.src = dataUrl;
                    };
                    reader.readAsDataURL(file);
                  }}
                />
              </Space>
            ) : null}
            {!readOnly ? (
              <>
                <Typography.Text strong>Current label_id</Typography.Text>
                <Input value={labelId} onChange={(e) => setLabelId(e.target.value)} />
                <Typography.Text strong>Image URL override</Typography.Text>
                <Input
                  placeholder="https://… or leave empty"
                  value={imageOverride}
                  onChange={(e) => setImageOverride(e.target.value)}
                />
                <Typography.Text strong>Prelabel</Typography.Text>
                <Select
                  style={{ width: "100%" }}
                  value={selectedModel}
                  onChange={(value) => setSelectedModel(value)}
                  options={prelabelModels.map((m) => ({
                    value: m.name,
                    label: m.mode ? `${m.name} (${m.mode})` : m.name,
                  }))}
                  disabled={prelabelRunning}
                />
                {prelabelModels.find((m) => m.name === selectedModel)?.mode ===
                "stub" ? (
                  <Alert
                    type="info"
                    showIcon
                    message="Selected model is in stub mode"
                    description="Set YOLO_WEIGHTS / SAM_WEIGHTS / LLM_* on the ML service for real inference."
                  />
                ) : null}
                <Button
                  loading={prelabelRunning}
                  onClick={() => void onRunPrelabel()}
                  disabled={!task}
                >
                  Run prelabel
                </Button>
                {isVideoTask ? (
                  <Button
                    loading={prelabelRunning}
                    onClick={() => void onSamplePrelabel()}
                    disabled={!task}
                  >
                    Sample prelabel (2s × 10)
                  </Button>
                ) : null}
                {job?.status === "failed" ? (
                  <Button
                    loading={prelabelRunning}
                    onClick={() => void onRetryPrelabel()}
                    disabled={!task}
                  >
                    Retry job
                  </Button>
                ) : null}
                <Button
                  loading={accepting}
                  onClick={() => void onAcceptPrelabel()}
                  disabled={!task || candidateCount === 0}
                >
                  Accept candidates ({candidateCount})
                </Button>
                <Button
                  danger
                  loading={discarding}
                  onClick={() => void onDiscardPrelabel()}
                  disabled={!task || candidateCount === 0}
                >
                  Discard candidates ({candidateCount})
                </Button>
                {job ? (
                  <Typography.Text type="secondary">
                    Job {job.id.slice(0, 8)}… · {job.model} · {job.status} ·{" "}
                    {job.progress}%
                    {job.error ? ` · ${job.error}` : ""}
                  </Typography.Text>
                ) : null}
                <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
                  Orange dashed boxes are model candidates. WS events toast and refresh
                  this task when applicable.
                </Typography.Paragraph>
                <Button danger onClick={() => controllerRef.current?.deleteActive()}>
                  Delete selected
                </Button>
              </>
            ) : null}
          </Space>
        </Space>
      )}

      {compareMode && compareBucket ? (
        <Alert
          type="info"
          showIcon
          message={
            compareVersion != null
              ? `Comparing revision v${compareVersion} vs current canvas`
              : "Compare mode"
          }
          description={
            <Space direction="vertical" size="small" style={{ width: "100%" }}>
              <Typography.Text>
                Legend:{" "}
                <span style={{ color: "#52c41a" }}>green</span> only in revision
                {" · "}
                <span style={{ color: "#ff4d4f" }}>red</span> only in current
                {" · "}
                <span style={{ color: "#faad14" }}>amber</span> geometry changed
                (amber=revision, red dashed=current)
              </Typography.Text>
              {nonGeometryDiffRows(compareBucket).length ? (
                <Table
                  size="small"
                  pagination={false}
                  rowKey={(r) => `${r.kind}-${r.id}`}
                  dataSource={nonGeometryDiffRows(compareBucket)}
                  columns={[
                    { title: "Kind", dataIndex: "kind", width: 90 },
                    { title: "Type", dataIndex: "ann_type" },
                    { title: "Label", dataIndex: "label_id" },
                    {
                      title: "Id",
                      dataIndex: "id",
                      render: (id: string) => id.slice(0, 8),
                    },
                  ]}
                />
              ) : (
                <Typography.Text type="secondary">
                  No non-geometry diffs
                </Typography.Text>
              )}
            </Space>
          }
        />
      ) : null}

      <Drawer
        title="Annotation history"
        open={historyOpen}
        onClose={() => setHistoryOpen(false)}
        width={520}
      >
        <Table
          rowKey="id"
          loading={historyLoading}
          dataSource={historyRows}
          pagination={false}
          size="small"
          columns={[
            { title: "Ver", dataIndex: "version", width: 56 },
            {
              title: "When",
              dataIndex: "created_at",
              render: (v: string) => new Date(v).toLocaleString(),
            },
            {
              title: "Items",
              dataIndex: "items_json",
              render: (items: AnnotationRevision["items_json"]) => items.length,
            },
            {
              title: "Actor",
              dataIndex: "actor_id",
              render: (id: string) => id.slice(0, 8),
            },
            {
              title: "",
              key: "actions",
              width: 160,
              render: (_: unknown, row: AnnotationRevision) => (
                <Space size="small">
                  <Button size="small" onClick={() => onCompareRevision(row)}>
                    Compare
                  </Button>
                  <Button
                    size="small"
                    disabled={
                      (!roleLoading && !canAnnotate) || Boolean(lockBlocked)
                    }
                    onClick={() => void onRestoreRevision(row.id)}
                  >
                    Restore
                  </Button>
                </Space>
              ),
            },
          ]}
        />
      </Drawer>
    </Space>
  );
}
