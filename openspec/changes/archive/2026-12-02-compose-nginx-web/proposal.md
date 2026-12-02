# Proposal: compose-nginx-web

## Why

SRS deploy path is Compose → K8s with Nginx reverse proxy. Compose currently lacks web static + nginx entrypoint.

## What Changes

- `web/Dockerfile` multi-stage Vite build → nginx
- `deploy/nginx/default.conf` (or embedded) proxies `/api/` to api with WebSocket upgrade
- Compose services: `web` (or rename as gateway) publishing port 8080
- Update local-compose OpenSpec

## Out of Scope

- K8s manifests; TLS certs; production hardening beyond basics
