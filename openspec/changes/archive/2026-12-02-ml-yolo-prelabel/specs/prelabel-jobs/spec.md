# Spec Delta: prelabel-jobs

## ADDED Requirements

### Requirement: Worker embeds media bytes for ML infer
When executing a prelabel job, the system SHALL load each task’s media via the media service and include base64-encoded bytes in the ML infer request `inputs[].extra.image_b64`, subject to a configured maximum size.

#### Scenario: Infer payload includes image_b64
- **WHEN** a job runs for a task with readable media under the size limit
- **THEN** the ML infer request for that task includes non-empty `extra.image_b64`

#### Scenario: Media read or size failure marks job failed
- **WHEN** media cannot be read or exceeds the size limit for a task in the job
- **THEN** the job status becomes failed
- **AND** the job error describes the failure

### Requirement: API proxies ML models list
The system SHALL expose an authenticated endpoint that proxies the ML service models list so the web client does not call the ML service directly.

#### Scenario: Proxy models
- **WHEN** an authenticated user requests the API ml models endpoint and ML is reachable
- **THEN** the response includes the models returned by the ML service
