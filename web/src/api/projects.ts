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
