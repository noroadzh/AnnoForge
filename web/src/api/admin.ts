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
