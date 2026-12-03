# Proposal: v1-hardening-oidc-mask-admin

## Why

Optional O2–O8 shipped with starter gaps (fake OIDC callback, PNG-upload-only masks, Admin nav always visible, MVP docs). AnnoForge is now **1.0** — close those gaps in one change.

## What Changes

- Full OIDC authorization-code + PKCE + discovery; real email JIT; revise ADR 0011
- Canvas mask brush (keep PNG upload); revise ADR 0009
- Platform-admin nav gate + `/admin/me`; enforce `is_active` on login; admin API tests
- Docs/README/ops/backlog: 1.0 wording (no starter/MVP for these capabilities)

## Capabilities

- `user-auth`: OIDC complete login; inactive users blocked
- `platform-admin`: admin me + gating expectations
- `web-annotator-bbox` (or mask capability): brush tool for `ann_type: mask`
- `project-docs`: 1.0 documentation tone

## Impact

- `server/api` oidc/auth/admin; `web` AppLayout/Admin/Annotator; docs/ADR
- Non-goals: multi-IdP federation, OT, prod HA alerting
