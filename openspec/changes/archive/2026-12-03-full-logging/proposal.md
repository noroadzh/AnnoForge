# Proposal: full-logging

## Why

1.0 has project audit for sensitive ops, but no queryable application/error logs. Operators need platform system logs plus thicker security/ops audit.

## What Changes

- `system_logs` table + logging Handler (api); platform-admin list API + Admin UI
- Retention/min-level settings; stdout retained
- Widen audit: login ok/fail, user enable/disable, prelabel fail, oidc fail; admin global audit list
- Docs / SRS note

## Capabilities

- `system-logs` (new)
- `audit-log` (extend)
- `platform-admin` (extend UI/API)

## Impact

`server/api` models/routes/services; `web` AdminPage; `.env.example`; ops handbook
