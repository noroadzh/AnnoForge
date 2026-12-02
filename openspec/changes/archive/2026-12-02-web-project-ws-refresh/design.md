# Design: web-project-ws-refresh

After each task commit in worker: `hub.broadcast(..., {type: prelabel.progress, job_id, progress, status: running})`. ProjectDetail `useCallback` onEvent → `loadForProject` + optional toast. Keep payload small.
