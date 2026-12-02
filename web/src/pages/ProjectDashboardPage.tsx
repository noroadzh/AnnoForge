import { Alert, Card, Col, Row, Space, Statistic, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ApiError } from "../api/http";
import { fetchProjectStats, type ProjectStats } from "../api/stats";
import { useProjectStore } from "../stores/projectStore";
import { TASK_STATUSES } from "../types/task";

export function ProjectDashboardPage() {
  const { projectId = "" } = useParams();
  const loadOne = useProjectStore((s) => s.loadOne);
  const current = useProjectStore((s) => s.current);
  const [stats, setStats] = useState<ProjectStats | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    void loadOne(projectId);
    setLoading(true);
    setError(null);
    void fetchProjectStats(projectId)
      .then(setStats)
      .catch((e) => {
        const msg = e instanceof ApiError ? e.message : "Failed to load stats";
        setError(msg);
        message.error(msg);
      })
      .finally(() => setLoading(false));
  }, [projectId, loadOne]);

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <div>
        <Link to={`/projects/${projectId}`}>← {current?.name || "Project"}</Link>
        <Typography.Title level={3} style={{ margin: "8px 0 0" }}>
          Progress dashboard
        </Typography.Title>
      </div>

      {error ? <Alert type="error" message={error} showIcon /> : null}

      <Card loading={loading}>
        <Statistic title="Total tasks" value={stats?.total ?? 0} />
      </Card>

      <Typography.Title level={5} style={{ margin: 0 }}>
        By status
      </Typography.Title>
      <Row gutter={[16, 16]}>
        {TASK_STATUSES.map((status) => (
          <Col xs={12} sm={8} md={6} key={status}>
            <Card size="small" loading={loading}>
              <Statistic title={status} value={stats?.by_status?.[status] ?? 0} />
            </Card>
          </Col>
        ))}
      </Row>

      <Typography.Title level={5} style={{ margin: 0 }}>
        By assignee
      </Typography.Title>
      <Table
        rowKey={(row) => row.assignee_id || "unassigned"}
        loading={loading}
        pagination={false}
        dataSource={stats?.by_assignee ?? []}
        columns={[
          {
            title: "Assignee",
            render: (_: unknown, row) =>
              row.assignee_email || (row.assignee_id ? row.assignee_id.slice(0, 8) : "Unassigned"),
          },
          { title: "Tasks", dataIndex: "count" },
        ]}
      />
    </Space>
  );
}
