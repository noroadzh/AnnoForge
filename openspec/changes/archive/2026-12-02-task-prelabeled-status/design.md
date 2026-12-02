# Design: task-prelabeled-status

## Approach

Extend `TaskService.ALLOWED_STATUSES` with `prelabeled`. In `workers/tasks_prelabel.py`, after replacing annotations for each task, if `task.status` is in `{ready, in_progress, prelabeled}` set it to `prelabeled`. Do not demote `submitted`/`accepted`/`rejected`.

Web: add to `TASK_STATUSES` constant used by ProjectDetail filter and status select.

No migration — status is a free string column.
