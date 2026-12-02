# audit-log Specification

## Purpose

Records sensitive project operations such as annotation export and project archive for later accountability.

## Requirements

### Requirement: System records export and archive audit events
The system SHALL append an audit event when a member successfully exports project annotations (JSON or COCO) or when an admin archives a project. Each event SHALL include actor, project, action name, and optional metadata. Audit events SHALL NOT be updated or deleted by application APIs in this capability.

#### Scenario: JSON export creates audit event
- **WHEN** a member successfully exports annotations JSON for a project
- **THEN** an audit event with action export.annotations is stored for that actor and project

#### Scenario: COCO export creates audit event
- **WHEN** a member successfully exports COCO JSON for a project
- **THEN** an audit event with action export.coco is stored for that actor and project

#### Scenario: Archive creates audit event
- **WHEN** an admin archives a project
- **THEN** an audit event with action project.archive is stored for that actor and project

### Requirement: Admin can list project audit events
The system SHALL allow a project admin to list audit events for that project, newest first, including action, actor identity, timestamps, and optional metadata. Non-admins SHALL NOT receive the list.

#### Scenario: Admin lists events after export
- **WHEN** an admin requests audit events for a project that has export audit rows
- **THEN** the response includes those events ordered from newest to oldest

#### Scenario: Non-admin is forbidden
- **WHEN** a non-admin member requests audit events for a project
- **THEN** the API returns forbidden

### Requirement: System records project delete audit events
When an admin permanently deletes a project, the system SHALL append an audit event with action `project.delete` including actor and project identity in metadata.

#### Scenario: Delete creates audit event
- **WHEN** an admin deletes a project
- **THEN** an audit event with action project.delete is stored for that actor
