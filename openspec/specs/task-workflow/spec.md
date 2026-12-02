# task-workflow Specification

## Purpose
Supports basic task lifecycle by allowing status updates and listing tasks filtered by status.

## Requirements

### Requirement: Member can update task status
The system SHALL allow an authenticated project member to update a task's status to a supported value.

#### Scenario: Mark task submitted
- **WHEN** a member patches a task status to submitted
- **THEN** a subsequent get shows status submitted

### Requirement: Member can filter tasks by status
The system SHALL support listing project tasks filtered by status query parameter.

#### Scenario: Filter ready tasks
- **WHEN** a member lists tasks with status=ready
- **THEN** only tasks with that status are returned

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

### Requirement: Annotator can submit a task from the annotator page
The web annotator SHALL allow an annotator who can edit the task to mark the task status as `submitted` without leaving the page, using the existing task status update API.

#### Scenario: Submit from annotator toolbar
- **WHEN** an annotator clicks Submit on an unlocked editable task
- **THEN** the task status becomes submitted via the task status API
