# Spec Delta

## ADDED Requirements

### Requirement: Admin can archive a project
The system SHALL allow a project admin to set a project's status to `archived` via an update endpoint. Status values SHALL be limited to `active` and `archived`.

#### Scenario: Archive project
- **WHEN** an admin patches a project status to archived
- **THEN** the project status becomes archived

### Requirement: Default project list excludes archived
The system SHALL exclude archived projects from the default project list for the current user. Clients MAY request archived projects via an explicit status query.

#### Scenario: Default list hides archived
- **WHEN** a member lists projects without a status filter after archiving one
- **THEN** the archived project is not included in the response
