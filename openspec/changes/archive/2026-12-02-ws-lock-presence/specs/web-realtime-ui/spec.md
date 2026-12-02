## ADDED Requirements

### Requirement: Annotator reacts to task.lock events
The annotator page SHALL update lock-blocked state when a `task.lock` event arrives for the open task, and SHALL attempt to acquire when the lock becomes free.

#### Scenario: Lock released clears block and retries
- **WHEN** the open task receives task.lock with locked_by null
- **THEN** the client attempts to acquire the lock again
