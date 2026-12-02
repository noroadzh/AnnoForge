# Design: prelabel-fail-ws

In `tasks_prelabel.py` failure path after committing failed status, `await hub.broadcast(project_id, {type: prelabel.done, job_id, status: failed, error})`. Need project_id from job before/after commit. Test: patch hub.broadcast and assert called on media-missing failure path.
