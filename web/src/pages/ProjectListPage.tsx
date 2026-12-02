import { Button, Form, Input, Modal, Space, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ApiError } from "../api/http";
import { useProjectStore } from "../stores/projectStore";
import type { Project } from "../types/project";

export function ProjectListPage() {
  const items = useProjectStore((s) => s.items);
  const loading = useProjectStore((s) => s.loading);
  const error = useProjectStore((s) => s.error);
  const loadList = useProjectStore((s) => s.loadList);
  const create = useProjectStore((s) => s.create);
  const [open, setOpen] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    void loadList();
  }, [loadList]);

  async function onCreate(values: { name: string; description?: string }) {
    setSubmitting(true);
    try {
      await create(values.name, values.description);
      message.success("Project created");
      setOpen(false);
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Create failed");
    } finally {
      setSubmitting(false);
    }
  }

  const columns = [
    {
      title: "Name",
      dataIndex: "name",
      render: (name: string, row: Project) => <Link to={`/projects/${row.id}`}>{name}</Link>,
    },
    { title: "Status", dataIndex: "status" },
    { title: "Description", dataIndex: "description" },
  ];

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <Space style={{ width: "100%", justifyContent: "space-between" }}>
        <Typography.Title level={3} style={{ margin: 0 }}>
          Projects
        </Typography.Title>
        <Button type="primary" onClick={() => setOpen(true)}>
          New project
        </Button>
      </Space>
      {error ? <Typography.Text type="danger">{error}</Typography.Text> : null}
      <Table
        rowKey="id"
        loading={loading}
        dataSource={items}
        columns={columns}
        pagination={false}
      />
      <Modal
        title="New project"
        open={open}
        onCancel={() => setOpen(false)}
        footer={null}
        destroyOnHidden
      >
        <Form layout="vertical" onFinish={onCreate}>
          <Form.Item name="name" label="Name" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="description" label="Description">
            <Input.TextArea rows={3} />
          </Form.Item>
          <Button type="primary" htmlType="submit" loading={submitting} block>
            Create
          </Button>
        </Form>
      </Modal>
    </Space>
  );
}
