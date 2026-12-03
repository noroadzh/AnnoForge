import { apiFetch } from "./http";

export type AdminMe = {
  is_platform_admin: boolean;
};

export type AdminUser = {
  id: string;
  email: string;
  display_name: string;
  is_active: boolean;
};

export type AdminProject = {
  id: string;
  name: string;
  status: string;
};

export type SystemLog = {
  id: string;
  created_at: string;
  level: string;
  logger_name: string;
  message: string;
  service: string;
  request_id: string | null;
  extra_json: Record<string, unknown>;
};

export type AdminAuditEvent = {
  id: string;
  created_at: string;
  actor_id: string | null;
  actor_email: string | null;
  project_id: string | null;
  action: string;
  resource_type: string;
  resource_id: string | null;
  meta_json: Record<string, unknown>;
};

export function fetchAdminMe(): Promise<AdminMe> {
  return apiFetch<AdminMe>("/admin/me");
}

export function listAdminUsers(): Promise<AdminUser[]> {
  return apiFetch<AdminUser[]>("/admin/users");
}

export function setAdminUserActive(userId: string, is_active: boolean): Promise<AdminUser> {
  return apiFetch<AdminUser>(`/admin/users/${userId}`, {
    method: "PATCH",
    body: JSON.stringify({ is_active }),
  });
}

export function listAdminProjects(): Promise<AdminProject[]> {
  return apiFetch<AdminProject[]>("/admin/projects");
}

export function listSystemLogs(params?: {
  level?: string;
  q?: string;
  limit?: number;
}): Promise<SystemLog[]> {
  const sp = new URLSearchParams();
  if (params?.level) sp.set("level", params.level);
  if (params?.q) sp.set("q", params.q);
  if (params?.limit) sp.set("limit", String(params.limit));
  const qs = sp.toString();
  return apiFetch<SystemLog[]>(`/admin/system-logs${qs ? `?${qs}` : ""}`);
}

export function listAdminAuditEvents(limit = 100): Promise<AdminAuditEvent[]> {
  return apiFetch<AdminAuditEvent[]>(
    `/admin/audit-events?limit=${encodeURIComponent(String(limit))}`,
  );
}
