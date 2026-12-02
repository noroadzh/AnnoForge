import { Button, Layout, Space, Typography } from "antd";
import { Outlet, useNavigate } from "react-router-dom";
import { useAuthStore } from "../stores/authStore";

const { Header, Content } = Layout;

export function AppLayout() {
  const user = useAuthStore((s) => s.user);
  const logout = useAuthStore((s) => s.logout);
  const navigate = useNavigate();

  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Header
        style={{
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          background: "#001529",
        }}
      >
        <Typography.Text
          style={{ color: "#fff", fontSize: 18, cursor: "pointer" }}
          onClick={() => navigate("/projects")}
        >
          AnnoForge
        </Typography.Text>
        <Space>
          <Typography.Text style={{ color: "#fff" }}>
            {user?.display_name || user?.email}
          </Typography.Text>
          <Button
            size="small"
            onClick={() => {
              void logout().then(() => navigate("/login"));
            }}
          >
            Logout
          </Button>
        </Space>
      </Header>
      <Content style={{ padding: 24, maxWidth: 960, margin: "0 auto", width: "100%" }}>
        <Outlet />
      </Content>
    </Layout>
  );
}
