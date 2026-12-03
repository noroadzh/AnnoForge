# Design: collab-lock-list-force

## Decisions

1. `TaskLockService.release(user, task_id, *, force=False)`: if force, `require_role(..., "admin")` then clear lock regardless of holder; else existing holder-or-free behavior.
2. Route: `DELETE /api/v1/tasks/{id}/lock?force=true` (query bool). Non-admin force → 403.
3. Web: `releaseTaskLock(id, { force?: boolean })` appends `?force=true`.
4. ProjectDetailPage: after tasks load, `Promise.all(getTaskLock)` map by task id; Tag column; admin Button Force unlock → confirm → release force → refresh map. Also update map from WS `task.lock`.
5. Annotator: on `task.lock` with `!held` while `holdLockRef.current`, clear hold, set blocked message “Lock was released by an admin”, stop heartbeat.

## Non-Goals

OT, batch lock API, MyTasks force unlock.
