import { Alert, Button, Space, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ApiError } from "../api/http";
import { listTasks, updateTaskStatus } from "../api/tasks";
import { useProjectRole } from "../features/auth/useProjectRole";
import { useProjectStore } from "../stores/projectStore";
import type { Task } from "../types/task";

export function ProjectReviewPage() {
  const { projectId = "" } = useParams();
  const { canAdmin, loading: roleLoading } = useProjectRole(projectId);
  const adminOk = !roleLoading && canAdmin;
  const loadOne = useProjectStore((s) => s.loadOne);
  const current = useProjectStore((s) => s.current);
  const [items, setItems] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);

  async function refresh() {
    setLoading(true);
    try {
      setItems(await listTasks(projectId, { status: "submitted" }));
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Failed to load queue");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadOne(projectId);
    void refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [projectId]);

  async function onReview(taskId: string, status: "accepted" | "rejected") {
    try {
      await updateTaskStatus(taskId, status);
      message.success(`Marked ${status}`);
      await refresh();
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Review failed");
    }
  }

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <div>
        <Link to={`/projects/${projectId}`}>← {current?.name || "Project"}</Link>
        <Typography.Title level={3} style={{ margin: "8px 0 0" }}>
          Review queue
        </Typography.Title>
        <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
          Submitted tasks waiting for accept / reject.
        </Typography.Paragraph>
      </div>

      {!adminOk && !roleLoading ? (
        <Alert
          type="info"
          showIcon
          message="Only project admins can accept or reject. You can still open tasks read-only."
        />
      ) : null}

      <Table
        rowKey="id"
        loading={loading || roleLoading}
        dataSource={items}
        pagination={false}
        columns={[
          {
            title: "Task",
            dataIndex: "id",
            render: (id: string) => (
              <Link to={`/projects/${projectId}/tasks/${id}`}>{id.slice(0, 8)}…</Link>
            ),
          },
          { title: "Modality", dataIndex: "modality" },
          {
            title: "Assignee",
            dataIndex: "assignee_email",
            render: (email: string | null | undefined) => email || "—",
          },
          { title: "Media", dataIndex: "media_key", ellipsis: true },
          {
            title: "Actions",
            key: "actions",
            render: (_: unknown, row: Task) => (
              <Space>
                <Link to={`/projects/${projectId}/tasks/${row.id}`}>Open</Link>
                {adminOk ? (
                  <>
                    <Button
                      size="small"
                      type="primary"
                      onClick={() => void onReview(row.id, "accepted")}
                    >
                      Accept
                    </Button>
                    <Button
                      size="small"
                      danger
                      onClick={() => void onReview(row.id, "rejected")}
                    >
                      Reject
                    </Button>
                  </>
                ) : null}
              </Space>
            ),
          },
        ]}
      />
    </Space>
  );
}
