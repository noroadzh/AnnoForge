# task-lock Specification

## Purpose

Gives exclusive short-lived soft locks on tasks so two annotators do not edit the same task concurrently.

## Requirements

### Requirement: Annotator can acquire a soft lock on a task
The system SHALL allow an annotator to acquire an exclusive soft lock on a task for a limited TTL when the task is unlocked or the lock is expired.

#### Scenario: Acquire free task
- **WHEN** an annotator acquires a lock on an unlocked task
- **THEN** the lock is held by that user until expiry or release

#### Scenario: Conflict when locked by another
- **WHEN** an annotator tries to lock a task held by another user with a valid lock
- **THEN** the API returns a conflict including the current holder
