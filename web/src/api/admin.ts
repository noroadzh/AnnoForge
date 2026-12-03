import { apiFetch } from "./http";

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
