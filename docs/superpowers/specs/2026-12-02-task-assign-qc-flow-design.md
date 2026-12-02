# Design: task-assign-qc-flow (Wave 1)

Approved approach A: lightweight assignee + dedicated QC page + My Tasks.

## Scope

- Wire `tasks.assignee_id` (already in DB) through API/UI.
- Admin assigns project members; annotators see `/my-tasks`; admins review `/projects/:id/review`.
- Reuse existing Accept/Reject status transitions.

## Non-goals

SSO, org tenancy, email notify, OT, visual revision diff, Wave 2–3 pages.

## API

- `TaskOut`: `assignee_id`, `assignee_email` (joined).
- `PATCH /tasks/{id}` body extends with optional `assignee_id` (admin); status rules unchanged.
- `GET /projects/{id}/tasks?status=&assignee_id=` (admin/member); `assignee_id=me` resolves to current user.
- `GET /me/tasks?status=` — tasks assigned to current user across accessible projects.

## Web

- Nav: Projects | My tasks.
- Project detail: assignee column + admin Select to assign; link to Review.
- `/my-tasks`: table → open annotator.
- `/projects/:id/review`: submitted (default) list → open task / Accept / Reject.

## Roles

- Assign: admin.
- Annotate assigned + submit: annotator+.
- QC accept/reject: admin (existing).
