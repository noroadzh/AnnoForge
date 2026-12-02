## ADDED Requirements

### Requirement: Annotator can restore a prior annotation revision
The system SHALL allow an annotator to restore a stored revision's items onto the task when the provided version matches the current annotation_version, producing a new revision snapshot.

#### Scenario: Restore prior revision
- **WHEN** an annotator restores a revision with the current version
- **THEN** task annotations match that revision's items and version increments
