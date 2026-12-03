import { Alert, Button, Card, Form, Input, Typography } from "antd";
import { useState } from "react";
import { Link, Navigate, useNavigate, useSearchParams } from "react-router-dom";
import { ApiError, setToken } from "../api/http";
import { useAuthStore } from "../stores/authStore";

type LoginForm = { email: string; password: string };

export function LoginPage() {
  const login = useAuthStore((s) => s.login);
  const token = useAuthStore((s) => s.token);
  const ready = useAuthStore((s) => s.ready);
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  if (ready && token) {
    return <Navigate to="/projects" replace />;
  }

  // OIDC callback may land with ?oidc_token=
  const oidcToken = params.get("oidc_token");
  if (oidcToken && ready && !token) {
    setToken(oidcToken);
    void useAuthStore.getState().restore().then(() => navigate("/projects"));
  }

  async function onFinish(values: LoginForm) {
    setLoading(true);
    setError(null);
    try {
      await login(values.email, values.password);
      const next = params.get("next");
      navigate(next && next.startsWith("/") ? next : "/projects");
    } catch (e) {
      setError(e instanceof ApiError ? e.message : "Login failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ display: "grid", placeItems: "center", minHeight: "100vh" }}>
      <Card title="Login" style={{ width: 360 }}>
        {error ? <Alert type="error" message={error} style={{ marginBottom: 16 }} /> : null}
        <Form layout="vertical" onFinish={onFinish}>
          <Form.Item name="email" label="Email" rules={[{ required: true, type: "email" }]}>
            <Input autoComplete="email" />
          </Form.Item>
          <Form.Item name="password" label="Password" rules={[{ required: true, min: 6 }]}>
            <Input.Password autoComplete="current-password" />
          </Form.Item>
          <Button type="primary" htmlType="submit" block loading={loading}>
            Sign in
          </Button>
        </Form>
        <Button
          block
          style={{ marginTop: 8 }}
          href="/api/v1/auth/oidc/login"
        >
          Login with SSO (OIDC)
        </Button>
        <Typography.Paragraph style={{ marginTop: 16, marginBottom: 0 }}>
          No account? <Link to="/register">Register</Link>
        </Typography.Paragraph>
      </Card>
    </div>
  );
}
