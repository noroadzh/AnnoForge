# task-media-access Specification

## Purpose

Allows authorized project members to download the binary media associated with a task so clients can display it without relying on public URLs.

## Requirements

### Requirement: Member can fetch task media bytes
The system SHALL expose an authenticated endpoint that returns the media bytes for a task when the caller can access the task's project and the media object exists.

#### Scenario: Accessible task with local media
- **WHEN** a project member requests media for a task whose media is stored and readable
- **THEN** the response is successful and contains the media payload

### Requirement: Unauthorized or missing media is rejected clearly
The system SHALL deny media access when the caller lacks project access, and SHALL return not found when the task or media object does not exist.

#### Scenario: Non-member denied
- **WHEN** a user without project membership requests task media
- **THEN** the system responds with forbidden
