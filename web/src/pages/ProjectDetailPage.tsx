import {
  Alert,
  Button,
  Form,
  Input,
  Modal,
  Select,
  Space,
  Table,
  Tag,
  Typography,
  Upload,
  message,
} from "antd";
import { useCallback, useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ApiError } from "../api/http";
import { extractAnnotationTypes, getLabelSchema } from "../api/labelSchema";
import { getTaskLock, releaseTaskLock, type TaskLock } from "../api/locks";
import { listMembers } from "../api/members";
import { uploadProjectMediaBatch } from "../api/media";
import { importProjectMediaZip } from "../api/mediaZip";
import { useProjectRole } from "../features/auth/useProjectRole";
import {
  formatPresenceLabel,
  presenceUsersFromEvent,
  type PresenceUser,
} from "../realtime/presence";
import { useProjectSocket } from "../realtime/useProjectSocket";
import type { ProjectEvent } from "../realtime/projectSocket";
import { usePrelabelStore } from "../stores/prelabelStore";
import { useProjectStore } from "../stores/projectStore";
import { useTaskStore } from "../stores/taskStore";
import type { Member } from "../types/members";
import { TASK_STATUSES, type Task } from "../types/task";

export function ProjectDetailPage() {
  const { id = "" } = useParams();
  const { canAnnotate, canAdmin, loading: roleLoading } = useProjectRole(id);
  const writeOk = !roleLoading && canAnnotate;
  const adminOk = !roleLoading && canAdmin;
  const annotatorStatuses = TASK_STATUSES.filter(
    (s) => s !== "accepted" && s !== "rejected",
  );
  const current = useProjectStore((s) => s.current);
  const projectLoading = useProjectStore((s) => s.loading);
  const projectError = useProjectStore((s) => s.error);
  const loadOne = useProjectStore((s) => s.loadOne);
  const clearCurrent = useProjectStore((s) => s.clearCurrent);

  const tasks = useTaskStore((s) => s.items);
  const taskLoading = useTaskStore((s) => s.loading);
  const taskError = useTaskStore((s) => s.error);
  const statusFilter = useTaskStore((s) => s.statusFilter);
  const loadForProject = useTaskStore((s) => s.loadForProject);
  const setStatusFilter = useTaskStore((s) => s.setStatusFilter);
  const createTask = useTaskStore((s) => s.create);
  const [onlineUsers, setOnlineUsers] = useState<PresenceUser[]>([]);
  const updateStatus = useTaskStore((s) => s.updateStatus);
  const updateAssignee = useTaskStore((s) => s.updateAssignee);
  const clearTasks = useTaskStore((s) => s.clear);

  const prelabelModels = usePrelabelStore((s) => s.models);
  const selectedModel = usePrelabelStore((s) => s.selectedModel);
  const prelabelRunning = usePrelabelStore((s) => s.running);
  const loadModels = usePrelabelStore((s) => s.loadModels);
  const setSelectedModel = usePrelabelStore((s) => s.setSelectedModel);
  const startPrelabel = usePrelabelStore((s) => s.start);
  const pollUntilDone = usePrelabelStore((s) => s.pollUntilDone);
  const clearPrelabel = usePrelabelStore((s) => s.clear);

  const [open, setOpen] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [importingZip, setImportingZip] = useState(false);
  const [selectedTaskIds, setSelectedTaskIds] = useState<string[]>([]);
  const [allowedModalities, setAllowedModalities] = useState<string[]>([]);
  const [members, setMembers] = useState<Member[]>([]);
  const [locksByTask, setLocksByTask] = useState<Record<string, TaskLock>>({});

  const allModalities = [
    "image",
    "video",
    "text",
    "audio",
    "llm_preference",
  ] as const;

  useEffect(() => {
    void loadOne(id);
    void loadForProject(id);
    void loadModels();
    void (async () => {
      try {
        const schema = await getLabelSchema(id);
        setAllowedModalities(extractAnnotationTypes(schema.definition_json ?? {}));
      } catch {
        setAllowedModalities([]);
      }
    })();
    void (async () => {
      try {
        setMembers(await listMembers(id));
      } catch {
        setMembers([]);
      }
    })();
    return () => {
      clearCurrent();
      clearTasks();
      clearPrelabel();
    };
  }, [id, loadOne, loadForProject, clearCurrent, clearTasks, loadModels, clearPrelabel]);

  useEffect(() => {
    if (!tasks.length) {
      setLocksByTask({});
      return;
    }
    let cancelled = false;
    void (async () => {
      const entries = await Promise.all(
        tasks.map(async (t) => {
          try {
            return [t.id, await getTaskLock(t.id)] as const;
          } catch {
            return null;
          }
        }),
      );
      if (cancelled) return;
      const next: Record<string, TaskLock> = {};
      for (const row of entries) {
        if (row) next[row[0]] = row[1];
      }
      setLocksByTask(next);
    })();
    return () => {
      cancelled = true;
    };
  }, [tasks]);

  async function onAssigneeChange(taskId: string, assigneeId: string | null) {
    try {
      await updateAssignee(taskId, assigneeId);
      message.success(assigneeId ? "Assigned" : "Unassigned");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Assign failed");
    }
  }

  const onSocketEvent = useCallback(
    (event: ProjectEvent) => {
      const presence = presenceUsersFromEvent(event);
      if (presence) {
        setOnlineUsers(presence);
        return;
      }
      if (event.type === "prelabel.done") {
        message.info(`Prelabel ${String(event.status)}`);
        void loadForProject(id);
        return;
      }
      if (event.type === "task.lock" && event.task_id) {
        const taskId = String(event.task_id);
        const held = Boolean(event.held);
        setLocksByTask((prev) => ({
          ...prev,
          [taskId]: {
            task_id: taskId,
            locked_by: held && event.locked_by ? String(event.locked_by) : null,
            locked_until:
              held && typeof event.locked_until === "string"
                ? event.locked_until
                : null,
            holder_email:
              held && typeof event.holder_email === "string"
                ? event.holder_email
                : null,
            held_by_me: false,
          },
        }));
        return;
      }
      if (
        event.type === "annotation.updated" ||
        event.type === "prelabel.progress" ||
        event.type === "task.updated"
      ) {
        void loadForProject(id);
      }
    },
    [id, loadForProject],
  );
  useProjectSocket(id, onSocketEvent, Boolean(id));

  async function onForceUnlock(taskId: string) {
    try {
      await releaseTaskLock(taskId, { force: true });
      message.success("Lock force-released");
      setLocksByTask((prev) => ({
        ...prev,
        [taskId]: {
          task_id: taskId,
          locked_by: null,
          locked_until: null,
          holder_email: null,
          held_by_me: false,
        },
      }));
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Force unlock failed");
    }
  }

  async function onFilterChange(value: string) {
    setStatusFilter(value);
    await loadForProject(id, value);
  }

  async function onStatusChange(taskId: string, status: string) {
    try {
      await updateStatus(taskId, status);
      message.success("Status updated");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Update status failed");
    }
  }

  async function onReview(taskId: string, status: "accepted" | "rejected") {
    await onStatusChange(taskId, status);
  }

  async function onBatchReview(status: "accepted" | "rejected") {
    const targets = tasks.filter(
      (t) => selectedTaskIds.includes(t.id) && t.status === "submitted",
    );
    if (!targets.length) {
      message.info("Select submitted tasks to review");
      return;
    }
    for (const t of targets) {
      try {
        await updateStatus(t.id, status);
      } catch (e) {
        message.error(
          e instanceof ApiError ? e.message : `Failed to ${status} ${t.id.slice(0, 8)}`,
        );
        return;
      }
    }
    message.success(`Marked ${targets.length} task(s) ${status}`);
    setSelectedTaskIds([]);
  }

  async function onCreate(values: {
    modality: string;
    media_key?: string;
    text_body?: string;
    prompt?: string;
    response_a?: string;
    response_b?: string;
  }) {
    setSubmitting(true);
    try {
      if (values.modality === "text") {
        const text = (values.text_body ?? "").trim();
        if (!text) {
          message.error("Text body is required");
          return;
        }
        await createTask(id, {
          modality: "text",
          media_key: values.media_key?.trim() || "",
          meta: { text },
        });
      } else if (values.modality === "llm_preference") {
        const prompt = (values.prompt ?? "").trim();
        const response_a = (values.response_a ?? "").trim();
        const response_b = (values.response_b ?? "").trim();
        if (!prompt || !response_a || !response_b) {
          message.error("Prompt and both responses are required");
          return;
        }
        await createTask(id, {
          modality: "llm_preference",
          media_key: "",
          meta: { prompt, response_a, response_b },
        });
      } else {
        await createTask(id, {
          modality: values.modality,
          media_key: values.media_key ?? "",
        });
      }
      message.success("Task created");
      setOpen(false);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Create failed");
    } finally {
      setSubmitting(false);
    }
  }

  async function onUploadFiles(files: File[]) {
    if (!files.length) return;
    setUploading(true);
    try {
      const result = await uploadProjectMediaBatch(id, files);
      if (result.ok.length) {
        message.success(
          result.ok.length === 1
            ? "Media uploaded"
            : `Uploaded ${result.ok.length} files`,
        );
      }
      if (result.failed.length) {
        const names = result.failed.map((f) => f.name).join(", ");
        message.error(
          result.failed.length === 1
            ? `Upload failed: ${names} (${result.failed[0].message})`
            : `${result.failed.length} uploads failed: ${names}`,
        );
      }
      await loadForProject(id);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Upload failed");
    } finally {
      setUploading(false);
    }
  }

  async function onImportZip(file: File) {
    setImportingZip(true);
    try {
      const result = await importProjectMediaZip(id, file);
      message.success(
        result.created.length
          ? `Imported ${result.created.length} task(s) from zip`
          : "Zip imported with no media files",
      );
      if (result.skipped.length) {
        message.info(`Skipped ${result.skipped.length} zip member(s)`);
      }
      await loadForProject(id);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Zip import failed");
    } finally {
      setImportingZip(false);
    }
  }

  async function onBatchPrelabel() {
    if (!selectedTaskIds.length) {
      message.warning("Select at least one task");
      return;
    }
    const started = await startPrelabel(id, selectedTaskIds, {
      interval_sec: 2,
      max_frames: 10,
      t_start: 0,
    });
    if (!started) {
      message.error(usePrelabelStore.getState().error ?? "Prelabel failed to start");
      return;
    }
    message.success(`Prelabel job started (${selectedTaskIds.length} tasks)`);
    if (started.status === "succeeded") {
      await loadForProject(id);
      setSelectedTaskIds([]);
      return;
    }
    const done = await pollUntilDone(started.id, { intervalMs: 1000 });
    if (done?.status === "succeeded") {
      message.success("Batch prelabel finished");
      await loadForProject(id);
      setSelectedTaskIds([]);
    } else if (done?.status === "failed") {
      message.error(done.error || "Prelabel failed");
    }
  }

  if (projectError) {
    return (
      <Space direction="vertical">
        <Link to="/projects">← Projects</Link>
        <Alert type="error" message={projectError} showIcon />
      </Space>
    );
  }

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <Space style={{ width: "100%", justifyContent: "space-between", alignItems: "flex-start" }}>
        <div>
          <Link to="/projects">← Projects</Link>
          <Typography.Title level={3} style={{ margin: "8px 0 0" }}>
            {projectLoading && !current ? "Loading…" : current?.name}
          </Typography.Title>
          {current ? (
            <Typography.Paragraph type="secondary">
              {current.description || "No description"}
            </Typography.Paragraph>
          ) : null}
          <Typography.Text type="secondary">
            {formatPresenceLabel(onlineUsers)}
          </Typography.Text>
        </div>
        <Space wrap>
          <Link to={`/projects/${id}/dashboard`}>
            <Button disabled={!current}>Dashboard</Button>
          </Link>
          <Link to={`/projects/${id}/review`}>
            <Button disabled={!current}>Review queue</Button>
          </Link>
          <Link to={`/projects/${id}/settings`}>
            <Button disabled={!current}>Settings</Button>
          </Link>
        </Space>
      </Space>

      <Space style={{ width: "100%", justifyContent: "space-between" }}>
        <Space>
          <Typography.Title level={4} style={{ margin: 0 }}>
            Tasks
          </Typography.Title>
          <Select
            style={{ width: 160 }}
            value={statusFilter}
            onChange={(value) => void onFilterChange(value)}
            options={[
              { value: "", label: "All statuses" },
              ...TASK_STATUSES.map((s) => ({ value: s, label: s })),
            ]}
          />
        </Space>
        <Space wrap>
          {writeOk ? (
            <>
              <Select
                style={{ width: 200 }}
                value={selectedModel}
                onChange={(value) => setSelectedModel(value)}
                options={prelabelModels.map((m) => ({
                  value: m.name,
                  label: m.mode ? `${m.name} (${m.mode})` : m.name,
                }))}
                disabled={prelabelRunning}
              />
              <Button
                loading={prelabelRunning}
                disabled={!current || selectedTaskIds.length === 0}
                onClick={() => void onBatchPrelabel()}
              >
                Run prelabel ({selectedTaskIds.length})
              </Button>
              {adminOk ? (
                <>
                  <Button
                    disabled={!current || selectedTaskIds.length === 0}
                    onClick={() => void onBatchReview("accepted")}
                  >
                    Accept selected
                  </Button>
                  <Button
                    danger
                    disabled={!current || selectedTaskIds.length === 0}
                    onClick={() => void onBatchReview("rejected")}
                  >
                    Reject selected
                  </Button>
                </>
              ) : null}
              <Upload
                accept="image/*,video/*,audio/*"
                multiple
                showUploadList={false}
                disabled={!current || uploading}
                beforeUpload={(file, fileList) => {
                  if (file === fileList[fileList.length - 1]) {
                    void onUploadFiles(fileList as File[]);
                  }
                  return false;
                }}
              >
                <Button loading={uploading} disabled={!current}>
                  Upload media
                </Button>
              </Upload>
              <Upload
                accept=".zip,application/zip"
                showUploadList={false}
                disabled={!current || importingZip}
                beforeUpload={(file) => {
                  void onImportZip(file as File);
                  return false;
                }}
              >
                <Button loading={importingZip} disabled={!current}>
                  Import zip
                </Button>
              </Upload>
              <Button type="primary" onClick={() => setOpen(true)} disabled={!current}>
                New task
              </Button>
            </>
          ) : null}
        </Space>
      </Space>
      {taskError ? <Typography.Text type="danger">{taskError}</Typography.Text> : null}
      <Table
        rowKey="id"
        loading={taskLoading}
        dataSource={tasks}
        pagination={false}
        rowSelection={
          writeOk
            ? {
                selectedRowKeys: selectedTaskIds,
                onChange: (keys) => setSelectedTaskIds(keys.map(String)),
              }
            : undefined
        }
        columns={[
          {
            title: "ID",
            dataIndex: "id",
            ellipsis: true,
            render: (taskId: string) => (
              <Link to={`/projects/${id}/tasks/${taskId}`}>{taskId}</Link>
            ),
          },
          { title: "Modality", dataIndex: "modality" },
          {
            title: "Status",
            dataIndex: "status",
            render: (status: string, row: Task) =>
              writeOk ? (
                <Select
                  value={status}
                  style={{ width: 140 }}
                  options={(adminOk
                    ? [...TASK_STATUSES]
                    : [
                        ...annotatorStatuses,
                        ...(status === "accepted" || status === "rejected"
                          ? [status]
                          : []),
                      ]
                  ).map((s) => ({ value: s, label: s }))}
                  onChange={(value) => void onStatusChange(row.id, value)}
                />
              ) : (
                status
              ),
          },
          { title: "Media key", dataIndex: "media_key" },
          {
            title: "Assignee",
            key: "assignee",
            render: (_: unknown, row: Task) =>
              adminOk ? (
                <Select
                  allowClear
                  placeholder="Unassigned"
                  style={{ width: 180 }}
                  value={row.assignee_id ?? undefined}
                  options={members.map((m) => ({
                    value: m.user_id,
                    label: m.email,
                  }))}
                  onChange={(value) =>
                    void onAssigneeChange(row.id, value ?? null)
                  }
                />
              ) : (
                row.assignee_email || "—"
              ),
          },
          { title: "Ann. version", dataIndex: "annotation_version" },
          {
            title: "Review",
            key: "review",
            render: (_: unknown, row: Task) =>
              adminOk && row.status === "submitted" ? (
                <Space size="small">
                  <Button size="small" type="primary" onClick={() => void onReview(row.id, "accepted")}>
                    Accept
                  </Button>
                  <Button size="small" danger onClick={() => void onReview(row.id, "rejected")}>
                    Reject
                  </Button>
                </Space>
              ) : (
                "—"
              ),
          },
          {
            title: "Lock",
            key: "lock",
            render: (_: unknown, row: Task) => {
              const lock = locksByTask[row.id];
              const held = Boolean(lock?.locked_by);
              return (
                <Space size="small" wrap>
                  {held ? (
                    <Tag color="orange">{lock?.holder_email ?? "Locked"}</Tag>
                  ) : (
                    <Typography.Text type="secondary">—</Typography.Text>
                  )}
                  {adminOk && held ? (
                    <Button
                      size="small"
                      danger
                      onClick={() => void onForceUnlock(row.id)}
                    >
                      Force unlock
                    </Button>
                  ) : null}
                </Space>
              );
            },
          },
          {
            title: "Annotate",
            key: "annotate",
            render: (_: unknown, row: Task) => (
              <Link to={`/projects/${id}/tasks/${row.id}`}>Open</Link>
            ),
          },
        ]}
      />

      <Modal
        title="New task"
        open={open}
        onCancel={() => setOpen(false)}
        footer={null}
        destroyOnHidden
      >
        <Form
          layout="vertical"
          initialValues={{
            modality: "image",
            media_key: "",
            text_body: "",
            prompt: "",
            response_a: "",
            response_b: "",
          }}
          onFinish={(values) => void onCreate(values)}
        >
          <Form.Item name="modality" label="Modality" rules={[{ required: true }]}>
            <Select
              options={(allowedModalities.length
                ? allModalities.filter((m) => allowedModalities.includes(m))
                : [...allModalities]
              ).map((m) => ({ value: m, label: m }))}
            />
          </Form.Item>
          <Form.Item shouldUpdate={(prev, next) => prev.modality !== next.modality} noStyle>
            {({ getFieldValue }) => {
              const modality = getFieldValue("modality");
              if (modality === "text") {
                return (
                  <Form.Item
                    name="text_body"
                    label="Text body"
                    rules={[{ required: true, message: "Enter text to annotate" }]}
                  >
                    <Input.TextArea rows={4} placeholder="Paste text to annotate" />
                  </Form.Item>
                );
              }
              if (modality === "llm_preference") {
                return (
                  <>
                    <Form.Item
                      name="prompt"
                      label="Prompt"
                      rules={[{ required: true, message: "Enter prompt" }]}
                    >
                      <Input.TextArea rows={2} />
                    </Form.Item>
                    <Form.Item
                      name="response_a"
                      label="Response A"
                      rules={[{ required: true, message: "Enter response A" }]}
                    >
                      <Input.TextArea rows={3} />
                    </Form.Item>
                    <Form.Item
                      name="response_b"
                      label="Response B"
                      rules={[{ required: true, message: "Enter response B" }]}
                    >
                      <Input.TextArea rows={3} />
                    </Form.Item>
                  </>
                );
              }
              return (
                <Form.Item name="media_key" label="Media key" rules={[{ required: true }]}>
                  <Input placeholder="e.g. demo/1.jpg" />
                </Form.Item>
              );
            }}
          </Form.Item>
          <Button type="primary" htmlType="submit" loading={submitting} block>
            Create
          </Button>
        </Form>
      </Modal>
    </Space>
  );
}
