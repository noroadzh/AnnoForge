# Design

## Context

See `proposal.md` — Why. Backend already exposes prelabel jobs, accept-prelabel, and `/api/v1/ws?token=` with `subscribe` + broadcasts `prelabel.done` / `annotation.updated`. Mock model id: `mock-detect`.

## Goals / Non-Goals

**Goals:**
- Annotator side panel: Run prelabel, job status, Accept candidates
- Candidate styling on Fabric rects (`source=model` or `status=candidate`)
- Project WS hook + toasts; refresh open task on relevant events
- Vite proxy WebSocket for `/api`

**Non-Goals:**
- Multi-task batch UI; job list page; OT; reconnect storm handling beyond simple retry; server changes

## Decisions

1. **Default model** `mock-detect`; `task_ids: [currentTaskId]`.
2. **Progress:** create job → poll `GET /prelabel-jobs/{id}` every 1s until terminal **and** listen for WS `prelabel.done` (either path can complete UI).
3. **WS hook** `useProjectSocket(projectId)` used from AnnotatorPage (and optionally ProjectDetail later — start with Annotator only for YAGNI).
4. **Candidates:** serializer/controller preserve `source`/`status`; dashed orange stroke for candidates.
5. **Accept:** `POST .../accept-prelabel` with empty body (accept all); then `annotationStore.load`.
6. **Vite:** `proxy./api.ws = true` (or `ws: true` on `/api` proxy entry).

## Risks / Trade-offs

- [Eager Celery finishes before WS connect] → polling covers  
- [WS tests flaky in jsdom] → unit-test message handler only  
- [Cross-origin WS] → same-origin via Vite proxy

## Migration Plan

- Frontend-only

## Open Questions

- None (recommended defaults)
