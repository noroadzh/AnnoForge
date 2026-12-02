## ADDED Requirements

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
