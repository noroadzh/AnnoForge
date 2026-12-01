# accept-prelabel Specification

## Purpose
Lets annotators accept model candidate annotations so they become editable human annotations.

## Requirements

### Requirement: Member can accept candidate annotations
The system SHALL provide an endpoint to accept candidate annotations on a task, changing their source/status appropriately and bumping annotation_version.

#### Scenario: Accept all candidates
- **WHEN** a member calls accept-prelabel on a task that has candidate annotations
- **THEN** those candidates are no longer status candidate
- **AND** annotation_version increases
