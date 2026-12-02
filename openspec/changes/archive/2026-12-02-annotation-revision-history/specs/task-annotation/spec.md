## ADDED Requirements

### Requirement: System records annotation revision snapshots
After a successful annotation replace, the system SHALL store a revision row with the new version and items snapshot for that task.

#### Scenario: Put creates a revision
- **WHEN** an annotator PUTs annotations with a matching version
- **THEN** GET annotation-revisions includes an entry for the new version

### Requirement: Members can list recent annotation revisions
The system SHALL allow project members to list recent revisions for a task, newest first.

#### Scenario: Member lists revisions
- **WHEN** a member requests annotation revisions for a task they can access
- **THEN** the response is a list ordered from newest to oldest
