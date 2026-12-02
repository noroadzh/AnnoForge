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
