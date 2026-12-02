import { ApiError, getToken } from "./http";
import type { Task } from "../types/task";

export type ZipImportResult = {
  created: Task[];
  skipped: string[];
};

export async function importProjectMediaZip(
  projectId: string,
  file: File,
): Promise<ZipImportResult> {
  const headers = new Headers();
  const token = getToken();
  if (token) headers.set("Authorization", `Bearer ${token}`);
  const body = new FormData();
  body.append("file", file);
  const response = await fetch(`/api/v1/projects/${projectId}/media/import-zip`, {
    method: "POST",
    headers,
    body,
  });
  if (response.status === 401) {
    throw new ApiError("UNAUTHORIZED", "Unauthorized", 401);
  }
  if (!response.ok) {
    const data = (await response.json().catch(() => ({}))) as {
      code?: string;
      message?: string;
    };
    throw new ApiError(
      data.code ?? "HTTP_ERROR",
      data.message ?? `Request failed (${response.status})`,
      response.status,
    );
  }
  return (await response.json()) as ZipImportResult;
}
