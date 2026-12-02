# Design: task-soft-lock

DB soft lock on `tasks.locked_by` + `tasks.locked_until` (UTC). TTL default 300s. Acquire: if expired or null or same user → set; else 409. Heartbeat extends. Release clears. Viewer can GET; annotator+ mutate. Web: acquire on Annotator mount; 60s heartbeat; release on unmount.
