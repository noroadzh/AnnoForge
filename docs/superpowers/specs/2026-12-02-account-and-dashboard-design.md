# Design: Wave 2 account + Wave 3 dashboard

## Wave 2 — Account self-service
- `PATCH /auth/me` — update `display_name`
- `POST /auth/me/password` — `{current_password, new_password}`
- Page `/account` with two forms; nav link from header

## Wave 3 — Project progress dashboard
- `GET /projects/{id}/stats` — counts by status + by assignee (email)
- Page `/projects/:id/dashboard` — Ant Design Statistic/Table; link from project detail

Non-goals: SSO, email reset, org-wide analytics.
