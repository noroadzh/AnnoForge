# Spec Delta: realtime-events

## ADDED Requirements

### Requirement: Prelabel failure is broadcast on the project channel
When a prelabel job fails, the system SHALL broadcast a `prelabel.done` event with status `failed` on the project WebSocket channel so subscribed clients can update without relying only on polling.

#### Scenario: Failed job notifies subscribers
- **WHEN** a prelabel worker marks a job failed
- **THEN** a project-scoped `prelabel.done` event with status failed is broadcast
