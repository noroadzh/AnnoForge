import { Alert, Button, Input, Radio, Space, Typography, message } from "antd";
import { useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getProject } from "../api/projects";
import { listTasks } from "../api/tasks";
import { CanvasController } from "../features/annotation/CanvasController";
import { resolveImageUrl } from "../features/annotation/imageUrl";
import { useAnnotationStore } from "../stores/annotationStore";
import type { Task } from "../types/task";

export function AnnotatorPage() {
  const { projectId = "", taskId = "" } = useParams();
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const controllerRef = useRef<CanvasController | null>(null);
  const labelRef = useRef("object");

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

  const [task, setTask] = useState<Task | null>(null);
  const [projectName, setProjectName] = useState("");
  const [labelId, setLabelId] = useState("object");
  const [imageOverride, setImageOverride] = useState("");
  const [tool, setTool] = useState<"draw" | "select">("draw");
  const [taskError, setTaskError] = useState<string | null>(null);

  labelRef.current = labelId;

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
    void load(taskId);
    return () => clear();
  }, [taskId, load, clear]);

  useEffect(() => {
    if (!canvasRef.current || !task) return;
    const controller = new CanvasController(canvasRef.current, {
      getLabelId: () => labelRef.current,
      onChange: () => {
        setLocalItems(controller.exportItems());
      },
    });
    controllerRef.current = controller;
    const url = resolveImageUrl(task.media_key, imageOverride);
    void controller.setBackgroundImage(url).then(() => {
      controller.loadFromItems(useAnnotationStore.getState().items);
      controller.setDrawMode(tool === "draw");
    });
    return () => {
      controller.dispose();
      controllerRef.current = null;
    };
    // Re-init when task or image URL changes; items loaded via separate effect
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [task, imageOverride, setLocalItems]);

  useEffect(() => {
    const c = controllerRef.current;
    if (!c || loading) return;
    c.loadFromItems(items);
  }, [items, loading]);

  useEffect(() => {
    controllerRef.current?.setDrawMode(tool === "draw");
  }, [tool]);

  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (e.key === "Delete" || e.key === "Backspace") {
        const tag = (e.target as HTMLElement)?.tagName;
        if (tag === "INPUT" || tag === "TEXTAREA") return;
        controllerRef.current?.deleteActive();
      }
    }
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  async function onSave() {
    const exported = controllerRef.current?.exportItems() ?? items;
    const ok = await save(exported);
    if (ok) message.success("Saved");
    else if (useAnnotationStore.getState().conflict) {
      message.error("Version conflict — reload and retry");
    } else {
      message.error(useAnnotationStore.getState().error ?? "Save failed");
    }
  }

  async function onReload() {
    await load(taskId);
    message.info("Reloaded annotations");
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
            {dirty ? " · unsaved" : ""}
            {task ? ` · media_key: ${task.media_key || "(empty)"}` : ""}
          </Typography.Text>
        </div>
        <Space>
          <Button onClick={() => void onReload()} disabled={loading || saving}>
            Reload
          </Button>
          <Button type="primary" loading={saving} onClick={() => void onSave()}>
            Save
          </Button>
        </Space>
      </Space>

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

      <Space align="start" size="large" wrap>
        <div style={{ overflow: "auto", border: "1px solid #d9d9d9", background: "#fff" }}>
          <canvas ref={canvasRef} />
        </div>
        <Space direction="vertical" style={{ width: 260 }}>
          <Typography.Text strong>Tool</Typography.Text>
          <Radio.Group
            value={tool}
            onChange={(e) => setTool(e.target.value)}
            optionType="button"
            options={[
              { label: "Draw", value: "draw" },
              { label: "Select", value: "select" },
            ]}
          />
          <Typography.Text strong>Current label_id</Typography.Text>
          <Input value={labelId} onChange={(e) => setLabelId(e.target.value)} />
          <Typography.Text strong>Image URL override</Typography.Text>
          <Input
            placeholder="https://… or leave empty"
            value={imageOverride}
            onChange={(e) => setImageOverride(e.target.value)}
          />
          <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
            Draw mode: drag on canvas. Select mode: move/resize; Delete key removes
            selection. Save writes all boxes with optimistic versioning.
          </Typography.Paragraph>
          <Button danger onClick={() => controllerRef.current?.deleteActive()}>
            Delete selected
          </Button>
        </Space>
      </Space>
    </Space>
  );
}
