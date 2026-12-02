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

### Requirement: Worker embeds media bytes for ML infer
When executing a prelabel job for image (or other media-backed) modalities, the system SHALL load each task’s media via the media service and include base64-encoded bytes in the ML infer request `inputs[].extra.image_b64`, subject to a configured maximum size.

#### Scenario: Infer payload includes image_b64
- **WHEN** a job runs for a task with readable media under the size limit
- **THEN** the ML infer request for that task includes non-empty `extra.image_b64`

#### Scenario: Media read or size failure marks job failed
- **WHEN** media cannot be read or exceeds the size limit for a task in the job
- **THEN** the job status becomes failed
- **AND** the job error describes the failure

### Requirement: Prelabel supports text and preference tasks without image bytes
When a prelabel job targets text or llm_preference tasks, the system SHALL call the ML infer API with modality-appropriate extras from task meta and SHALL NOT require image media bytes.

#### Scenario: Text task prelabel with llm-preference
- **WHEN** a prelabel job runs llm-preference on a text task with meta text
- **THEN** the job can succeed and write preference_pair candidates without loading image media

### Requirement: API proxies ML models list
The system SHALL expose an authenticated endpoint that proxies the ML service models list so the web client does not call the ML service directly.

#### Scenario: Proxy models
- **WHEN** an authenticated user requests the API ml models endpoint and ML is reachable
- **THEN** the response includes the models returned by the ML service

### Requirement: Video prelabel sends a poster frame as image input
When building ML infer input for a video task, the system SHALL extract a still frame and provide it as `image_b64` with modality image for vision adapters.

#### Scenario: JPEG bytes labeled as video pass through
- **WHEN** video media bytes are a JPEG
- **THEN** infer input modality is image and image_b64 decodes to those bytes

#### Scenario: Audio modality is not sent as image_b64
- **WHEN** modality is audio
- **THEN** build_infer_input raises a clear ValueError
