import { apiFetch } from "./http";

export type AuditEvent = {
  id: string;
  created_at: string;
  actor_id: string;
  actor_email: string | null;
  project_id: string | null;
  action: string;
  resource_type: string;
  resource_id: string | null;
  meta_json: Record<string, unknown>;
};

export function listAuditEvents(
  projectId: string,
  limit = 100,
): Promise<AuditEvent[]> {
  return apiFetch<AuditEvent[]>(
    `/projects/${projectId}/audit-events?limit=${encodeURIComponent(String(limit))}`,
  );
}
