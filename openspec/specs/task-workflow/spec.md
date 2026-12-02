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

### Requirement: Admin can accept or reject submitted tasks
The system SHALL allow a project admin to set task status to `accepted` or `rejected`. Non-admin members SHALL NOT be able to set those review statuses via the status API.

#### Scenario: Admin accepts submitted task
- **WHEN** an admin patches a task status to accepted
- **THEN** the task status is accepted

#### Scenario: Annotator cannot accept
- **WHEN** an annotator patches a task status to accepted
- **THEN** the API returns forbidden

### Requirement: Task status changes are broadcast on the project channel
When a task status is updated successfully, the system SHALL emit a `task.updated` event on the project realtime channel including task id and new status.

#### Scenario: Status patch notifies subscribers
- **WHEN** a member successfully patches task status
- **THEN** a project-scoped `task.updated` event is broadcast

### Requirement: Admin can assign a project member to a task
The system SHALL allow a project admin to set or clear a task's assignee to a project member via task update. Non-admins SHALL NOT assign.

#### Scenario: Admin assigns annotator
- **WHEN** an admin PATCHes a task with assignee_id of a project member
- **THEN** subsequent task GET includes that assignee_id and assignee_email

#### Scenario: Non-admin cannot assign
- **WHEN** an annotator PATCHes assignee_id
- **THEN** the API returns forbidden

### Requirement: Tasks can be listed by assignee
The system SHALL allow filtering project tasks by assignee_id, including a me alias for the current user.

#### Scenario: List my assigned tasks in project
- **WHEN** a member lists project tasks with assignee_id=me
- **THEN** only tasks assigned to that user are returned

### Requirement: Current user can list assigned tasks across projects
The system SHALL provide an endpoint listing tasks assigned to the current user across projects they can access.

#### Scenario: Me tasks returns assigned rows
- **WHEN** an authenticated user requests their assigned tasks
- **THEN** the response includes tasks where assignee_id equals that user

### Requirement: Member can read project task progress stats
The system SHALL provide project-scoped statistics with total task count, counts by status, and counts by assignee.

#### Scenario: Stats reflect statuses
- **WHEN** a member requests project stats after creating tasks in different statuses
- **THEN** by_status counts match those tasks
