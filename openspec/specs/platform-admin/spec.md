# platform-admin Specification

## Purpose
Platform-wide administration for allow-listed operators (users/projects), separate from project roles.

## Requirements

### Requirement: Platform admin self-check endpoint
The API SHALL expose `GET /api/v1/admin/me` returning whether the current user is a platform admin (email allow-list). Non-admins receive 403 on other `/admin/*` routes but MAY call `/admin/me` with `{ "is_platform_admin": false }` without leaking the allow-list.

#### Scenario: Admin me for allow-listed email
- **WHEN** an authenticated user whose email is in `ANNOFORGE_PLATFORM_ADMIN_EMAILS` calls `GET /admin/me`
- **THEN** the response has `is_platform_admin: true`

#### Scenario: Non-admin cannot list users
- **WHEN** a non-allow-listed user calls `GET /admin/users`
- **THEN** the API returns 403

### Requirement: Web shows Admin nav only for platform admins
The web shell SHALL show the Admin navigation entry only when `/admin/me` reports `is_platform_admin: true`.

#### Scenario: Non-admin hides Admin link
- **WHEN** a signed-in user with `is_platform_admin: false` views the app shell
- **THEN** the Admin navigation control is not shown

### Requirement: Admin console shows system logs
The platform admin web console SHALL provide a System logs view that loads `/admin/system-logs` with optional level filter and refresh.

#### Scenario: Admin opens system logs
- **WHEN** a platform admin opens `/admin`
- **THEN** they can view a System logs table populated from the admin API
