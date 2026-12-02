import { Alert, Select, Space, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ApiError } from "../api/http";
import { listMyTasks } from "../api/tasks";
import { TASK_STATUSES, type Task } from "../types/task";

export function MyTasksPage() {
  const [items, setItems] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");
  const [error, setError] = useState<string | null>(null);

  async function refresh(nextStatus = status) {
    setLoading(true);
    setError(null);
    try {
      setItems(await listMyTasks(nextStatus || undefined));
    } catch (e) {
      const msg = e instanceof ApiError ? e.message : "Failed to load my tasks";
      setError(msg);
      message.error(msg);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void refresh("");
    // initial load only
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <div>
        <Typography.Title level={3} style={{ margin: 0 }}>
          My tasks
        </Typography.Title>
        <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
          Tasks assigned to you across projects.
        </Typography.Paragraph>
      </div>

      <Select
        style={{ width: 180 }}
        value={status}
        onChange={(value) => {
          setStatus(value);
          void refresh(value);
        }}
        options={[
          { value: "", label: "All statuses" },
          ...TASK_STATUSES.map((s) => ({ value: s, label: s })),
        ]}
      />

      {error ? <Alert type="error" message={error} showIcon /> : null}

      <Table
        rowKey="id"
        loading={loading}
        dataSource={items}
        pagination={false}
        columns={[
          {
            title: "Task",
            dataIndex: "id",
            render: (taskId: string, row: Task) => (
              <Link to={`/projects/${row.project_id}/tasks/${taskId}`}>
                {taskId.slice(0, 8)}…
              </Link>
            ),
          },
          {
            title: "Project",
            dataIndex: "project_id",
            render: (projectId: string) => (
              <Link to={`/projects/${projectId}`}>{projectId.slice(0, 8)}…</Link>
            ),
          },
          { title: "Modality", dataIndex: "modality" },
          { title: "Status", dataIndex: "status" },
          { title: "Media", dataIndex: "media_key", ellipsis: true },
          {
            title: "",
            key: "open",
            render: (_: unknown, row: Task) => (
              <Link to={`/projects/${row.project_id}/tasks/${row.id}`}>Open</Link>
            ),
          },
        ]}
      />
    </Space>
  );
}
