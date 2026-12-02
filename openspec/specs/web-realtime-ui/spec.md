# web-realtime-ui Specification

## Purpose

Connects the browser to the project WebSocket channel so users receive lightweight notifications for prelabel completion and annotation updates without full collaboration.

## Requirements

### Requirement: Client can subscribe to project events with JWT
The web application SHALL open a WebSocket to the API using the session access token and subscribe to the current project id when the user is in a project-scoped view that needs events.

#### Scenario: Subscribe succeeds
- **WHEN** an authenticated user enters a project annotator or project view that enables realtime
- **THEN** the client sends a subscribe action for that project after connecting

### Requirement: Client surfaces prelabel and annotation events
The web application SHALL show a non-blocking notification for `prelabel.done` and `annotation.updated` events, and SHALL reload annotations when an event concerns the currently open task.

#### Scenario: Prelabel done for open task
- **WHEN** a `prelabel.done` event is received while the user has that project open
- **THEN** the user sees a notification and the open task annotator refreshes annotations when applicable

### Requirement: Project detail refreshes tasks from project events
The project detail page SHALL subscribe to the project WebSocket and refresh the task list when prelabel completes or annotations update.

#### Scenario: Prelabel done refreshes list
- **WHEN** a prelabel.done event arrives while viewing project detail
- **THEN** the task list is reloaded
