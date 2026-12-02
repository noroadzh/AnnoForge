# Spec Delta: audit-log

## ADDED Requirements

### Requirement: Admin can list project audit events
The system SHALL allow a project admin to list audit events for that project, newest first, including action, actor identity, timestamps, and optional metadata. Non-admins SHALL NOT receive the list.

#### Scenario: Admin lists events after export
- **WHEN** an admin requests audit events for a project that has export audit rows
- **THEN** the response includes those events ordered from newest to oldest

#### Scenario: Non-admin is forbidden
- **WHEN** a non-admin member requests audit events for a project
- **THEN** the API returns forbidden
