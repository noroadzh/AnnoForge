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

### Requirement: Prelabel progress is broadcast during a job
While a prelabel job runs, the system SHALL broadcast `prelabel.progress` events with job id and progress percentage on the project channel.

#### Scenario: Progress after each task
- **WHEN** the worker finishes prelabeling one task in a multi-task job
- **THEN** a prelabel.progress event is broadcast with updated progress

### Requirement: Prelabel events cross process boundaries via Redis
When the API and Celery worker run in separate processes, the system SHALL deliver project realtime events (including `prelabel.progress` and `prelabel.done`) to WebSocket subscribers connected to the API by bridging through Redis pub/sub (or an equivalent shared bus). When Redis is unavailable, the system MAY fall back to in-process broadcast so local/eager modes still work.

#### Scenario: Worker publish reaches API subscribers
- **WHEN** a Celery worker emits a project event and Redis is available
- **THEN** an API WebSocket subscriber for that project receives the event

#### Scenario: Fallback without Redis
- **WHEN** Redis publish fails or is unavailable
- **THEN** the emitter falls back to the in-process hub broadcast

### Requirement: Task status updates are broadcast
When a task status is updated successfully, the system SHALL broadcast a `task.updated` event with task id and status on the project channel.

#### Scenario: Status patch notifies subscribers
- **WHEN** a member successfully patches task status
- **THEN** a project-scoped `task.updated` event is broadcast

### Requirement: Soft lock changes are broadcast on the project realtime channel
When a task soft lock is acquired or released, the system SHALL emit a `task.lock` project event including task id and holder identity fields.

#### Scenario: Acquire emits task.lock
- **WHEN** an annotator acquires a task lock
- **THEN** subscribers receive an event with type task.lock for that task_id
