# Proposal: realtime-redis-bridge

## Why

M2 requires WS progress for prelabel. Celery worker and API are separate processes; today's in-process `hub.broadcast` from the worker never reaches API WebSocket clients under Compose (`CELERY_EAGER=false`).

## What Changes

- Redis pub/sub bridge on `ANNOFORGE_REDIS_URL`
- Producers `emit_project_event` → Redis publish (fallback local hub if Redis unavailable)
- API lifespan subscriber → local `hub.broadcast`
- Replace direct `hub.broadcast` in worker + task_service

## Non-Goals

- Multi-region bus, event persistence, OT, M3/M4 scope

## Capabilities

- Modified: `realtime-events`
