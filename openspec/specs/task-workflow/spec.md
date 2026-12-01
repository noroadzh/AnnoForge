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
