## ADDED Requirements

### Requirement: Soft lock changes are broadcast on the project realtime channel
When a task soft lock is acquired or released, the system SHALL emit a `task.lock` project event including task id and holder identity fields.

#### Scenario: Acquire emits task.lock
- **WHEN** an annotator acquires a task lock
- **THEN** subscribers receive an event with type task.lock for that task_id
