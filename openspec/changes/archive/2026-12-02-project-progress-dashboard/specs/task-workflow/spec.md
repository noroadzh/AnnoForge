## ADDED Requirements

### Requirement: Member can read project task progress stats
The system SHALL provide project-scoped statistics with total task count, counts by status, and counts by assignee.

#### Scenario: Stats reflect statuses
- **WHEN** a member requests project stats after creating tasks in different statuses
- **THEN** by_status counts match those tasks
