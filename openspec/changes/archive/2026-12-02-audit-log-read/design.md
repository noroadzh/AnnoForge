# Design: audit-log-read

`AuditService.list_for_project(user, project_id, limit=100)` → `require_role admin`, order `created_at desc`. Out schema includes actor_email via UserRepository. Web: `api/audit.ts` + Settings tab loads on mount when admin.
