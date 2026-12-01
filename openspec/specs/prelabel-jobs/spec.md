# prelabel-jobs Specification

## Purpose
Lets project members enqueue asynchronous pre-label jobs that call the ML service and persist candidate annotations for human review.

## Requirements

### Requirement: User can create a prelabel job for project tasks
The system SHALL allow an authenticated project member to create a prelabel job with a model name and list of task ids, enqueueing asynchronous execution.

#### Scenario: Create job
- **WHEN** a member posts a valid model and task ids for an accessible project
- **THEN** the system returns a job id with status queued or running
- **AND** schedules background execution

### Requirement: User can query job progress
The system SHALL expose job status and progress for accessible jobs.

#### Scenario: Get job
- **WHEN** a member gets a job by id they can access
- **THEN** the response includes status and progress fields

### Requirement: Successful job writes candidate annotations
When ML inference succeeds, the system SHALL write annotations with source model and candidate status on the target tasks.

#### Scenario: Job succeeds with mock ML
- **WHEN** a job runs against the mock ML adapter successfully
- **THEN** the affected tasks gain candidate annotations
- **AND** the job status becomes succeeded
