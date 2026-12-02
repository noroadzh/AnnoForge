# realtime-events Specification

## Purpose

Provides a WebSocket channel so clients can receive project-scoped events such as annotation updates and prelabel completion.

## Requirements

### Requirement: Authenticated client can subscribe to project events
The system SHALL accept a WebSocket connection authenticated with a JWT and allow subscription to a project the user can access.

#### Scenario: Connect with valid token
- **WHEN** a client opens the WebSocket with a valid bearer token query parameter
- **THEN** the connection is accepted

### Requirement: Prelabel failure is broadcast on the project channel
When a prelabel job fails, the system SHALL broadcast a `prelabel.done` event with status `failed` on the project WebSocket channel so subscribed clients can update without relying only on polling.

#### Scenario: Failed job notifies subscribers
- **WHEN** a prelabel worker marks a job failed
- **THEN** a project-scoped `prelabel.done` event with status failed is broadcast
