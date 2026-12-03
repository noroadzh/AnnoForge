# realtime-events Spec Delta

## ADDED Requirements

### Requirement: Project channel broadcasts presence.update
When a client subscribes to or leaves a project WebSocket room, the system SHALL broadcast a `presence.update` event listing currently connected users for that project (deduped by user id), including user id and email when available.

#### Scenario: Subscribe updates presence
- **WHEN** an authenticated user successfully subscribes to a project channel
- **THEN** subscribers receive `presence.update` including that user

#### Scenario: Disconnect updates presence
- **WHEN** a subscribed client disconnects
- **THEN** subscribers receive `presence.update` without that connection's user if no other sockets remain for them
