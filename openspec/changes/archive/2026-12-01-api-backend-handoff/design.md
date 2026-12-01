# Design

## Decisions

1. **Roles** ranked viewer < annotator < admin. Writes (annotations, upload, prelabel, status) require ≥ annotator; members + label-schema require admin.
2. **Add member** by existing user email (must already register).
3. **Export** GET `/api/v1/projects/{id}/export/annotations` → `{project_id, tasks:[{task, annotations}]}`.
4. **WS** `/api/v1/ws?token=` then client sends `{"action":"subscribe","project_id":"..."}`; hub broadcasts JSON events.
5. **Compose** multi-stage or slim Python images; api command uvicorn; worker celery; ml uvicorn :8001.

## Risks

- WS tests flaky → minimal connect test or skip if hard; prefer unit hub + one integration connect.
- Compose not run in CI this change — file presence + documented up command.
