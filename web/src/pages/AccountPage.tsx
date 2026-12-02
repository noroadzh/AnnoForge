import { Button, Card, Form, Input, Space, Typography, message } from "antd";
import { ApiError } from "../api/http";
import { useAuthStore } from "../stores/authStore";

export function AccountPage() {
  const user = useAuthStore((s) => s.user);
  const updateProfile = useAuthStore((s) => s.updateProfile);
  const changePassword = useAuthStore((s) => s.changePassword);

  async function onProfile(values: { display_name: string }) {
    try {
      await updateProfile(values.display_name);
      message.success("Profile updated");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Update failed");
    }
  }

  async function onPassword(values: {
    current_password: string;
    new_password: string;
  }) {
    try {
      await changePassword(values.current_password, values.new_password);
      message.success("Password changed");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Password change failed");
    }
  }

  return (
    <Space direction="vertical" size="large" style={{ width: "100%", maxWidth: 480 }}>
      <div>
        <Typography.Title level={3} style={{ margin: 0 }}>
          Account
        </Typography.Title>
        <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
          {user?.email}
        </Typography.Paragraph>
      </div>

      <Card title="Profile" size="small">
        <Form
          layout="vertical"
          initialValues={{ display_name: user?.display_name || "" }}
          key={user?.display_name || "profile"}
          onFinish={(v) => void onProfile(v)}
        >
          <Form.Item
            name="display_name"
            label="Display name"
            rules={[{ required: true, message: "Required" }]}
          >
            <Input />
          </Form.Item>
          <Button type="primary" htmlType="submit">
            Save profile
          </Button>
        </Form>
      </Card>

      <Card title="Change password" size="small">
        <Form layout="vertical" onFinish={(v) => void onPassword(v)}>
          <Form.Item
            name="current_password"
            label="Current password"
            rules={[{ required: true }]}
          >
            <Input.Password />
          </Form.Item>
          <Form.Item
            name="new_password"
            label="New password"
            rules={[{ required: true, min: 6 }]}
          >
            <Input.Password />
          </Form.Item>
          <Button type="primary" htmlType="submit">
            Update password
          </Button>
        </Form>
      </Card>
    </Space>
  );
}
