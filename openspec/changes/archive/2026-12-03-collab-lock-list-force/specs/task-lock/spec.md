## ADDED Requirements

### Requirement: Project admin can force-release a task lock

The system SHALL allow a project admin to release a soft lock held by another user via a force flag on the lock release endpoint, emitting the same `task.lock` event as a normal release.

#### Scenario: Admin force unlock

- **WHEN** a project admin deletes the task lock with force enabled while another user holds the lock
- **THEN** the lock is cleared and a `task.lock` event with `held=false` is emitted

#### Scenario: Non-admin cannot force unlock

- **WHEN** a non-admin annotator attempts to force-release another user's lock
- **THEN** the API rejects the request with forbidden or conflict semantics without clearing the lock
