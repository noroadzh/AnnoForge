## ADDED Requirements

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
