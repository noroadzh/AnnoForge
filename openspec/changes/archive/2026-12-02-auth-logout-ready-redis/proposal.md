# Proposal: auth-logout-ready-redis

## Why

Docs list logout and Redis-ready; JWT logout is client-only and `/ready` only pings DB.

## What

- `POST /auth/logout` → 204 (authenticated noop for JWT)
- Web calls logout then clears token
- `/ready` also probes Redis; 200 if DB ok (`degraded` if Redis down)
- Fix API overview paths (`/auth/me`, `/ready`)

## Non-Goals

- Token denylist / server-side session revoke
