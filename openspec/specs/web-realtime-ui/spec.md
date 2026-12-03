# web-realtime-ui Specification

## Purpose

Connect the browser to the project WebSocket channel for lightweight notifications (prelabel, annotation updates, locks, presence) without full OT collaboration.

## Requirements

### Requirement: Client can subscribe to project events with JWT
The web app SHALL open a WebSocket to the API using the session access token and subscribe to the current project id when the user is in a project-scoped view that needs events.

#### Scenario: Subscribe succeeds
- **WHEN** an authenticated user enters a realtime-enabled project annotator or project view
- **THEN** the client sends a subscribe operation for that project after connecting

### Requirement: Client presents prelabel and annotation events
The web app SHALL show non-blocking notifications for `prelabel.done` and `annotation.updated`, and reload annotations when the event concerns the currently open task.

#### Scenario: Prelabel done for open task
- **WHEN** a `prelabel.done` event is received while the user has that project open
- **THEN** the user sees a notification and the open task annotator refreshes annotations when applicable

### Requirement: Project detail refreshes tasks from project events
The project detail page SHALL subscribe to the project WebSocket and refresh the task list when prelabel completes or annotations update.

#### Scenario: Refresh list after prelabel done
- **WHEN** a `prelabel.done` event is received while viewing project detail
- **THEN** the task list reloads

### Requirement: Annotator responds to task.lock events
The annotator page SHALL update lock-blocked state when receiving a `task.lock` event for the open task, and retry acquire when the lock is released by others (unless the annotator just lost their own held lock to a force release).

#### Scenario: Retry acquire after others release
- **WHEN** the open task receives a `task.lock` with held false and the client did not hold the lock
- **THEN** the client attempts to acquire the lock again

### Requirement: UI shows project online presence
Project-scoped pages subscribed to the project WebSocket SHALL show current online user emails from `presence.update`.

#### Scenario: Annotator shows online list
- **WHEN** the annotator receives `presence.update` for the current project
- **THEN** the UI lists those user emails (or an empty-online hint)

### Requirement: Project task list shows lock occupancy
The project task list SHALL indicate when a task soft lock is held and by whom (when known).

#### Scenario: Locked task shows holder
- **WHEN** a task in the project list is soft-locked
- **THEN** the UI shows a lock indicator including the holder email when available

### Requirement: Admin can force unlock from the task list
Project admins SHALL be able to force-release a held lock from the project task list.

#### Scenario: Force unlock clears badge
- **WHEN** an admin force-unlocks a locked task from the list
- **THEN** the lock indicator for that task clears (or updates to unlocked)

### Requirement: Annotator notices force unlock of own lock
When an annotator holds a task lock and that lock is cleared remotely, the annotator UI SHALL enter a non-editing locked state with a clear message.

#### Scenario: Force release while editing
- **WHEN** the annotator's held lock is released via a `task.lock` event with held false
- **THEN** the UI stops treating the session as lock holder and informs the user that the lock was released
