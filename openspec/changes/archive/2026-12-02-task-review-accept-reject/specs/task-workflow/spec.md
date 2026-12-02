## ADDED Requirements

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
