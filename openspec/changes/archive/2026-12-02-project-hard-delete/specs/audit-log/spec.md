## ADDED Requirements

### Requirement: System records project delete audit events
When an admin permanently deletes a project, the system SHALL append an audit event with action `project.delete` including actor and project identity in metadata.

#### Scenario: Delete creates audit event
- **WHEN** an admin deletes a project
- **THEN** an audit event with action project.delete is stored for that actor
