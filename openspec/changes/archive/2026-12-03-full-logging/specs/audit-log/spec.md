## ADDED Requirements

### Requirement: System records authentication and admin security audits
The system SHALL append audit events for password login success/failure, OIDC failure when applicable, and platform-admin user enable/disable actions.

#### Scenario: Failed login audited
- **WHEN** a client posts invalid credentials to `/auth/login`
- **THEN** an audit event with action `auth.login_fail` is stored (email in metadata, no password)

#### Scenario: User disable audited
- **WHEN** a platform admin sets a user inactive
- **THEN** an audit event with action `user.disable` is stored

### Requirement: System records prelabel failure audits
When a prelabel job fails, the system SHALL append an audit event `prelabel.fail` with job/task metadata when a project context exists.

#### Scenario: Failed prelabel audited
- **WHEN** a prelabel job transitions to failed for a project task
- **THEN** an audit event with action `prelabel.fail` is stored for that project

### Requirement: Platform admins can list global audit events
`GET /api/v1/admin/audit-events` SHALL list recent audit events across projects (including null project) for platform admins only.

#### Scenario: Admin lists global audits
- **WHEN** a platform admin calls `GET /admin/audit-events`
- **THEN** the response includes recent audit events ordered newest first
