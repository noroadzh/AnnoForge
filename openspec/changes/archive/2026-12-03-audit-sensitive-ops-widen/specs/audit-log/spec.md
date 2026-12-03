# audit-log Spec Delta

## ADDED Requirements

### Requirement: System records task assign and review status audits
When an admin successfully assigns a task or sets task status to an accepted/rejected review status, the system SHALL append an audit event (`task.assign` or `task.status`) with actor, project, and task identity metadata.

#### Scenario: Assign creates audit
- **WHEN** an admin assigns a task to a project member
- **THEN** an audit event with action `task.assign` is stored for that project

#### Scenario: Accept creates audit
- **WHEN** an admin sets a task status to `accepted`
- **THEN** an audit event with action `task.status` is stored including the new status

### Requirement: System records annotation restore audits
When an annotator successfully restores an annotation revision, the system SHALL append an audit event with action `annotation.restore`.

#### Scenario: Restore creates audit
- **WHEN** a member restores a revision onto a task
- **THEN** an audit event with action `annotation.restore` is stored for that project
