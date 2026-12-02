# Design: realtime-redis-bridge

Channel `annoforge:realtime:events`, JSON `{project_id, event}`.

`emit_project_event(project_id, event)`:
1. Try `PUBLISH` via `redis.asyncio` using `settings.redis_url`
2. On success: return (API subscriber delivers)
3. On failure/unavailable: `await hub.broadcast(...)` (eager/tests without Redis)

API `lifespan`: start `subscribe_realtime` task; cancel on shutdown. Subscriber ignores malformed payloads; always `hub.broadcast`.

Idempotence: producers never local-broadcast when publish succeeds → no double WS.
