# Spec Delta: realtime-events

## ADDED Requirements

### Requirement: Prelabel progress is broadcast during a job
While a prelabel job runs, the system SHALL broadcast `prelabel.progress` events with job id and progress percentage on the project channel.

#### Scenario: Progress after each task
- **WHEN** the worker finishes prelabeling one task in a multi-task job
- **THEN** a prelabel.progress event is broadcast with updated progress
