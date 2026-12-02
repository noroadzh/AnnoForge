# Spec Delta: task-workflow

## ADDED Requirements

### Requirement: Prelabel success marks tasks prelabeled
When a prelabel job succeeds for a task, the system SHALL set that task's status to `prelabeled` unless the task is already in a terminal review status (`submitted`, `accepted`, or `rejected`).

#### Scenario: Ready task becomes prelabeled
- **WHEN** a prelabel job succeeds for a task in status ready
- **THEN** the task status is prelabeled and the task appears when listing with status=prelabeled

### Requirement: Clients may filter and set prelabeled status
The API SHALL accept `prelabeled` as a valid task status for PATCH and list filters.

#### Scenario: Filter by prelabeled
- **WHEN** a member lists project tasks with status=prelabeled
- **THEN** only tasks with that status are returned
