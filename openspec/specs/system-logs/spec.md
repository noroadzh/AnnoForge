# system-logs Specification

## Purpose
Persist API application logs for platform-admin query while retaining stdout emission.

## Requirements

### Requirement: API persists structured system logs
The main API SHALL persist application log records at or above a configured minimum level into a `system_logs` store, while still emitting logs to stdout.

#### Scenario: INFO and above are stored when min level is INFO
- **WHEN** the API emits an INFO log and `ANNOFORGE_SYSTEM_LOG_MIN_LEVEL` is INFO
- **THEN** a corresponding `system_logs` row exists with level INFO

### Requirement: Platform admins can list system logs
`GET /api/v1/admin/system-logs` SHALL allow platform admins to list recent system logs with optional level and text filters. Non-admins SHALL receive 403.

#### Scenario: Non-admin forbidden
- **WHEN** a non-platform-admin calls `GET /admin/system-logs`
- **THEN** the API returns 403

#### Scenario: Admin filters by level
- **WHEN** a platform admin lists system logs with `level=ERROR`
- **THEN** returned rows have level ERROR (or equivalent)
