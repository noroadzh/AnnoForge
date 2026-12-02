# Spec Delta: web-project-nav

## ADDED Requirements

### Requirement: User can filter project tasks by status
The web application SHALL allow filtering the project task list by a supported task status, requesting the list API with the corresponding status query parameter, and SHALL support listing all tasks without a status filter.

#### Scenario: Filter ready
- **WHEN** the user selects status ready on the project task list
- **THEN** the application requests tasks with status=ready
- **AND** the table shows only the returned tasks

### Requirement: User can update a task status from the project list
The web application SHALL allow changing a task’s status from the project task list via the task patch API and SHALL reflect the updated status in the list.

#### Scenario: Mark submitted
- **WHEN** the user sets a task’s status to submitted in the project list
- **THEN** the application patches the task with that status
- **AND** the list shows submitted for that task
