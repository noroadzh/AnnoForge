import { Spin } from "antd";
import { Navigate, useLocation } from "react-router-dom";
import { useAuthStore } from "../stores/authStore";

export function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const ready = useAuthStore((s) => s.ready);
  const token = useAuthStore((s) => s.token);
  const location = useLocation();

  if (!ready) {
    return (
      <div style={{ display: "grid", placeItems: "center", minHeight: "40vh" }}>
        <Spin />
      </div>
    );
  }

  if (!token) {
    const next = encodeURIComponent(location.pathname + location.search);
    return <Navigate to={`/login?next=${next}`} replace />;
  }

  return children;
}
