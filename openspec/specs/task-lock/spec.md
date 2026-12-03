# task-lock Specification

## Purpose

Provide short-lived exclusive soft locks on tasks so two annotators do not edit the same task concurrently.

## Requirements

### Requirement: Annotator can acquire a task soft lock
The system SHALL allow an annotator to acquire an exclusive soft lock with a finite TTL when the task is unlocked or the lock has expired.

#### Scenario: Acquire free task
- **WHEN** an annotator acquires a lock on an unlocked task
- **THEN** the lock is held by that user until expiry or release

#### Scenario: Conflict when another user holds the lock
- **WHEN** an annotator tries to lock a task still held by another user
- **THEN** the API returns a conflict including the current holder

### Requirement: Project admin can force-release a task lock
The system SHALL allow a project admin to release a soft lock held by another user via a force flag on the lock release endpoint, emitting the same `task.lock` event as a normal release.

#### Scenario: Admin force unlock
- **WHEN** a project admin deletes the task lock with force enabled while another user holds the lock
- **THEN** the lock is cleared and a `task.lock` event with `held=false` is emitted

#### Scenario: Non-admin cannot force unlock
- **WHEN** a non-admin annotator attempts to force-release another user's lock
- **THEN** the API rejects the request without clearing the lock
