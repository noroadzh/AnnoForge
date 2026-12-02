import { apiFetch } from "./http";
import type { Member } from "../types/members";

export function listMembers(projectId: string): Promise<Member[]> {
  return apiFetch<Member[]>(`/projects/${projectId}/members`);
}

export function addMember(
  projectId: string,
  body: { email: string; role: string },
): Promise<Member> {
  return apiFetch<Member>(`/projects/${projectId}/members`, {
    method: "POST",
    body: JSON.stringify(body),
  });
}

export function updateMemberRole(
  projectId: string,
  userId: string,
  role: string,
): Promise<Member> {
  return apiFetch<Member>(`/projects/${projectId}/members/${userId}`, {
    method: "PATCH",
    body: JSON.stringify({ role }),
  });
}

export function removeMember(projectId: string, userId: string): Promise<void> {
  return apiFetch<void>(`/projects/${projectId}/members/${userId}`, {
    method: "DELETE",
  });
}
