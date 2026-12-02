import { apiFetch } from "./http";
import type { Project } from "../types/project";

export function listProjects(): Promise<Project[]> {
  return apiFetch<Project[]>("/projects");
}

export function getProject(id: string): Promise<Project> {
  return apiFetch<Project>(`/projects/${id}`);
}

export function createProject(body: {
  name: string;
  description?: string;
}): Promise<Project> {
  return apiFetch<Project>("/projects", {
    method: "POST",
    body: JSON.stringify({ name: body.name, description: body.description ?? "" }),
  });
}

export function updateProjectStatus(
  projectId: string,
  status: "active" | "archived",
): Promise<Project> {
  return apiFetch<Project>(`/projects/${projectId}`, {
    method: "PATCH",
    body: JSON.stringify({ status }),
  });
}

export function archiveProject(projectId: string): Promise<Project> {
  return updateProjectStatus(projectId, "archived");
}

export function deleteProject(projectId: string): Promise<void> {
  return apiFetch<void>(`/projects/${projectId}`, { method: "DELETE" });
}
