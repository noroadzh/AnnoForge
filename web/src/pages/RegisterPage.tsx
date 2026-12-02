import { Alert, Button, Card, Form, Input, Typography } from "antd";
import { useState } from "react";
import { Link, Navigate, useNavigate } from "react-router-dom";
import { ApiError } from "../api/http";
import { useAuthStore } from "../stores/authStore";

type RegisterForm = {
  email: string;
  password: string;
  display_name: string;
};

export function RegisterPage() {
  const register = useAuthStore((s) => s.register);
  const token = useAuthStore((s) => s.token);
  const ready = useAuthStore((s) => s.ready);
  const navigate = useNavigate();
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  if (ready && token) {
    return <Navigate to="/projects" replace />;
  }

  async function onFinish(values: RegisterForm) {
    setLoading(true);
    setError(null);
    try {
      await register(values.email, values.password, values.display_name);
      navigate("/projects");
    } catch (e) {
      setError(e instanceof ApiError ? e.message : "Register failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ display: "grid", placeItems: "center", minHeight: "100vh" }}>
      <Card title="Register" style={{ width: 360 }}>
        {error ? <Alert type="error" message={error} style={{ marginBottom: 16 }} /> : null}
        <Form layout="vertical" onFinish={onFinish}>
          <Form.Item name="email" label="Email" rules={[{ required: true, type: "email" }]}>
            <Input autoComplete="email" />
          </Form.Item>
          <Form.Item name="display_name" label="Display name" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="password" label="Password" rules={[{ required: true, min: 6 }]}>
            <Input.Password autoComplete="new-password" />
          </Form.Item>
          <Button type="primary" htmlType="submit" block loading={loading}>
            Create account
          </Button>
        </Form>
        <Typography.Paragraph style={{ marginTop: 16, marginBottom: 0 }}>
          Already have an account? <Link to="/login">Login</Link>
        </Typography.Paragraph>
      </Card>
    </div>
  );
}
