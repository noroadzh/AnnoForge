# realtime-events Specification

## Purpose

Provides a WebSocket channel so clients can receive project-scoped events such as annotation updates and prelabel completion.

## Requirements

### Requirement: Authenticated client can subscribe to project events
The system SHALL accept a WebSocket connection authenticated with a JWT and allow subscription to a project the user can access.

#### Scenario: Connect with valid token
- **WHEN** a client opens the WebSocket with a valid bearer token query parameter
- **THEN** the connection is accepted
