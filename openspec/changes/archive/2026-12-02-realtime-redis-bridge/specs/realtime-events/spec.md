# Spec Delta: realtime-events

## ADDED Requirements

### Requirement: Prelabel events cross process boundaries via Redis
When the API and Celery worker run in separate processes, the system SHALL deliver project realtime events (including `prelabel.progress` and `prelabel.done`) to WebSocket subscribers connected to the API by bridging through Redis pub/sub (or an equivalent shared bus). When Redis is unavailable, the system MAY fall back to in-process broadcast so local/eager modes still work.

#### Scenario: Worker publish reaches API subscribers
- **WHEN** a Celery worker emits a project event and Redis is available
- **THEN** an API WebSocket subscriber for that project receives the event

#### Scenario: Fallback without Redis
- **WHEN** Redis publish fails or is unavailable
- **THEN** the emitter falls back to the in-process hub broadcast
