# Spec Delta: web-realtime-ui

## ADDED Requirements

### Requirement: Project detail refreshes tasks from project events
The project detail page SHALL subscribe to the project WebSocket and refresh the task list when prelabel completes or annotations update.

#### Scenario: Prelabel done refreshes list
- **WHEN** a prelabel.done event arrives while viewing project detail
- **THEN** the task list is reloaded
