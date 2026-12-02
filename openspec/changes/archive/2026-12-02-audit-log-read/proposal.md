# Proposal: audit-log-read

## Why

F-AUTH-03 writes audit on export/archive, but admins cannot list events in-product.

## What Changes

- `GET /projects/{id}/audit-events` (admin), newest first, limit
- Settings → Audit tab (admin-only table)
- Spec delta + API/web tests

## Non-Goals

- Delete/update events; non-admin read; member-remove auditing
