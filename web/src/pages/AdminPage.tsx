import { Alert, Button, Space, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { ApiError } from "../api/http";
import {
  fetchAdminMe,
  listAdminProjects,
  listAdminUsers,
  setAdminUserActive,
  type AdminProject,
  type AdminUser,
} from "../api/admin";

export function AdminPage() {
  const [users, setUsers] = useState<AdminUser[]>([]);
  const [projects, setProjects] = useState<AdminProject[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [isPlatformAdmin, setIsPlatformAdmin] = useState<boolean | null>(null);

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
    } catch (e) {
      setIsPlatformAdmin(false);
      setError(e instanceof ApiError ? e.message : "Admin access denied or failed");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void refresh();
  }, []);

  async function toggleActive(row: AdminUser) {
    try {
      const next = await setAdminUserActive(row.id, !row.is_active);
      setUsers((prev) => prev.map((u) => (u.id === next.id ? next : u)));
      message.success(next.is_active ? "User enabled" : "User disabled");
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
    </Space>
  );
}
