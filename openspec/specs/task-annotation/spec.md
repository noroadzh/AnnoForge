# task-annotation Specification

## Purpose
Manages annotation tasks under a project and persists annotation documents with optimistic concurrency for the labeling workflow.

## Requirements

### Requirement: User can create and list tasks in an accessible project
The system SHALL allow creating tasks under an accessible project (with modality and optional media_key) and listing those tasks.

#### Scenario: Create task
- **WHEN** a project member creates a task with modality and optional media_key
- **THEN** the system returns the task including id and status

#### Scenario: List tasks
- **WHEN** a project member lists tasks for the project
- **THEN** the response includes tasks belonging to that project

### Requirement: User can read and replace annotations with version check
The system SHALL allow reading annotations for a task and replacing them when the provided version matches the task's annotation_version, then increment the version.

#### Scenario: Save annotations success
- **WHEN** a member puts annotations with the current version
- **THEN** the system stores the annotations and returns the new version

#### Scenario: Version conflict
- **WHEN** a member puts annotations with a stale version
- **THEN** the system responds with a conflict error and does not apply the write

### Requirement: Unauthenticated access to task APIs is rejected
Task and annotation endpoints SHALL require authentication.

#### Scenario: Create task without auth
- **WHEN** a client creates a task without a valid token
- **THEN** the system responds with unauthorized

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

### Requirement: Annotator can restore a prior annotation revision
The system SHALL allow an annotator to restore a stored revision's items onto the task when the provided version matches the current annotation_version, producing a new revision snapshot.

#### Scenario: Restore prior revision
- **WHEN** an annotator restores a revision with the current version
- **THEN** task annotations match that revision's items and version increments
