import { useEffect, useState } from "react";
import { listMembers } from "../../api/members";
import { useAuthStore } from "../../stores/authStore";
import { canAdmin, canAnnotate } from "./roles";

export type ProjectRoleState = {
  role: string | null;
  loading: boolean;
  canAnnotate: boolean;
  canAdmin: boolean;
};

export function useProjectRole(projectId: string): ProjectRoleState {
  const userId = useAuthStore((s) => s.user?.id);
  const [role, setRole] = useState<string | null>(null);
  const [loading, setLoading] = useState(Boolean(projectId));

  useEffect(() => {
    if (!projectId || !userId) {
      setRole(null);
      setLoading(false);
      return;
    }
    let cancelled = false;
    setLoading(true);
    void (async () => {
      try {
        const members = await listMembers(projectId);
        if (cancelled) return;
        const mine = members.find((m) => m.user_id === userId);
        setRole(mine?.role ?? null);
      } catch {
        if (!cancelled) setRole(null);
      } finally {
        if (!cancelled) setLoading(false);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [projectId, userId]);

  return {
    role,
    loading,
    canAnnotate: canAnnotate(role),
    canAdmin: canAdmin(role),
  };
}
