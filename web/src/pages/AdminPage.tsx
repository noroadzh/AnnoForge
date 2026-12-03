import { Alert, Button, Input, Select, Space, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { ApiError } from "../api/http";
import {
  fetchAdminMe,
  listAdminAuditEvents,
  listAdminProjects,
  listAdminUsers,
  listSystemLogs,
  setAdminUserActive,
  type AdminAuditEvent,
  type AdminProject,
  type AdminUser,
  type SystemLog,
} from "../api/admin";

export function AdminPage() {
  const [users, setUsers] = useState<AdminUser[]>([]);
  const [projects, setProjects] = useState<AdminProject[]>([]);
  const [systemLogs, setSystemLogs] = useState<SystemLog[]>([]);
  const [auditEvents, setAuditEvents] = useState<AdminAuditEvent[]>([]);
  const [logLevel, setLogLevel] = useState<string | undefined>(undefined);
  const [logQuery, setLogQuery] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [logsLoading, setLogsLoading] = useState(false);
  const [isPlatformAdmin, setIsPlatformAdmin] = useState<boolean | null>(null);

  async function refreshLogs() {
    setLogsLoading(true);
    try {
      const [logs, audits] = await Promise.all([
        listSystemLogs({ level: logLevel, q: logQuery.trim() || undefined, limit: 100 }),
        listAdminAuditEvents(100),
      ]);
      setSystemLogs(logs);
      setAuditEvents(audits);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Failed to load logs");
    } finally {
      setLogsLoading(false);
    }
  }

  async function refresh() {
    setLoading(true);
    setError(null);
    try {
      const me = await fetchAdminMe();
      if (!me.is_platform_admin) {
        setIsPlatformAdmin(false);
        setUsers([]);
        setProjects([]);
        return;
      }
      setIsPlatformAdmin(true);
      const [u, p] = await Promise.all([listAdminUsers(), listAdminProjects()]);
      setUsers(u);
      setProjects(p);
      await refreshLogs();
    } catch (e) {
      setIsPlatformAdmin(false);
      setError(e instanceof ApiError ? e.message : "Admin access denied or failed");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  async function toggleActive(row: AdminUser) {
    try {
      const next = await setAdminUserActive(row.id, !row.is_active);
      setUsers((prev) => prev.map((u) => (u.id === next.id ? next : u)));
      message.success(next.is_active ? "User enabled" : "User disabled");
      void refreshLogs();
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Update failed");
    }
  }

  if (isPlatformAdmin === false) {
    return (
      <Space direction="vertical" size="large" style={{ width: "100%" }}>
        <Typography.Title level={3} style={{ margin: 0 }}>
          Platform admin
        </Typography.Title>
        <Alert type="warning" message="not a platform admin" showIcon />
        {error ? <Alert type="error" message={error} showIcon /> : null}
      </Space>
    );
  }

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <Typography.Title level={3} style={{ margin: 0 }}>
        Platform admin
      </Typography.Title>
      <Typography.Paragraph type="secondary">
        Requires ANNOFORGE_PLATFORM_ADMIN_EMAILS to include your account email.
      </Typography.Paragraph>
      {error ? <Alert type="error" message={error} showIcon /> : null}
      <Typography.Title level={5}>Users</Typography.Title>
      <Table
        rowKey="id"
        loading={loading || isPlatformAdmin === null}
        dataSource={users}
        pagination={false}
        columns={[
          { title: "Email", dataIndex: "email" },
          { title: "Name", dataIndex: "display_name" },
          {
            title: "Active",
            dataIndex: "is_active",
            render: (v: boolean) => (v ? "yes" : "no"),
          },
          {
            title: "Actions",
            render: (_: unknown, row: AdminUser) => (
              <Button size="small" danger={row.is_active} onClick={() => void toggleActive(row)}>
                {row.is_active ? "Disable" : "Enable"}
              </Button>
            ),
          },
        ]}
      />
      <Typography.Title level={5}>Projects</Typography.Title>
      <Table
        rowKey="id"
        loading={loading || isPlatformAdmin === null}
        dataSource={projects}
        pagination={false}
        columns={[
          { title: "Name", dataIndex: "name" },
          { title: "Status", dataIndex: "status" },
          { title: "ID", dataIndex: "id", ellipsis: true },
        ]}
      />

      <Typography.Title level={5}>System logs</Typography.Title>
      <Space wrap>
        <Select
          allowClear
          placeholder="Level"
          style={{ width: 140 }}
          value={logLevel}
          onChange={(v) => setLogLevel(v)}
          options={["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"].map((l) => ({
            value: l,
            label: l,
          }))}
        />
        <Input
          placeholder="Search message/logger"
          value={logQuery}
          onChange={(e) => setLogQuery(e.target.value)}
          style={{ width: 220 }}
          onPressEnter={() => void refreshLogs()}
        />
        <Button loading={logsLoading} onClick={() => void refreshLogs()}>
          Refresh logs
        </Button>
      </Space>
      <Table
        rowKey="id"
        size="small"
        loading={logsLoading}
        dataSource={systemLogs}
        pagination={{ pageSize: 20 }}
        columns={[
          { title: "Time", dataIndex: "created_at", width: 200, ellipsis: true },
          { title: "Level", dataIndex: "level", width: 100 },
          { title: "Logger", dataIndex: "logger_name", width: 160, ellipsis: true },
          { title: "Message", dataIndex: "message", ellipsis: true },
        ]}
      />

      <Typography.Title level={5}>Security audit (global)</Typography.Title>
      <Table
        rowKey="id"
        size="small"
        loading={logsLoading}
        dataSource={auditEvents}
        pagination={{ pageSize: 20 }}
        columns={[
          { title: "Time", dataIndex: "created_at", width: 200, ellipsis: true },
          { title: "Action", dataIndex: "action", width: 160 },
          {
            title: "Actor",
            dataIndex: "actor_email",
            width: 180,
            render: (email: string | null) => email || "—",
          },
          {
            title: "Project",
            dataIndex: "project_id",
            width: 120,
            ellipsis: true,
            render: (id: string | null) => id || "—",
          },
        ]}
      />
    </Space>
  );
}
