# web-prelabel-ui Specification

## Purpose

Lets annotators start a prelabel job for the current task, observe completion, review model candidates on the canvas, and accept them into human annotations via the existing API.

## Requirements

### Requirement: User can start a prelabel job for the current task
The web application SHALL allow an authenticated user on the annotator page to create a prelabel job targeting the current task with a **user-selected** model from the available models list (falling back to known defaults such as `mock-detect` and `yolo-detect` when the models API is unavailable).

#### Scenario: Start job with selected model
- **WHEN** the user selects a model and starts prelabel on an open task
- **THEN** the application creates a prelabel job using that model id and shows its status

### Requirement: User can refresh after job completion and see candidates
The web application SHALL refresh task annotations when a prelabel job for the current task completes successfully, and SHALL visually distinguish model candidate annotations from human ones on the canvas.

#### Scenario: Candidates appear after success
- **WHEN** a prelabel job for the open task reaches a succeeded status
- **THEN** the canvas reflects newly loaded candidate annotations distinctly from human boxes

### Requirement: User can accept prelabel candidates
The web application SHALL provide an action that calls the accept-prelabel API for the current task and then reloads annotations so accepted items are no longer treated only as candidates.

#### Scenario: Accept updates annotations
- **WHEN** the user accepts prelabel on a task that has candidates
- **THEN** the application calls accept-prelabel and refreshes the annotation set

### Requirement: User can discard prelabel candidates
The web application SHALL provide an action that calls the discard-prelabel API for the current task and then reloads annotations so discarded candidates no longer appear.

#### Scenario: Discard updates annotations
- **WHEN** the user triggers discard candidates on a task that has candidates
- **THEN** the application calls discard-prelabel and refreshes the annotation set

### Requirement: User can retry a failed prelabel job
The web application SHALL show the job error when a prelabel job fails and SHALL offer a retry action that calls the existing retry API.

#### Scenario: Retry after failure
- **WHEN** a prelabel job for the open task reaches failed status
- **THEN** the application displays the error and allows the user to retry the job

### Requirement: Fallback models include sam-segment
When the ML models API is unavailable, the web application SHALL include `sam-segment` among the fallback prelabel model options alongside mock and yolo entries.

#### Scenario: Fallback list has sam
- **WHEN** the models API fails and the annotator loads fallback models
- **THEN** `sam-segment` is available for selection

### Requirement: Fallback models include llm-preference
When the ML models API is unavailable, the web application SHALL include `llm-preference` among the fallback prelabel model options.

#### Scenario: Fallback list has llm-preference
- **WHEN** the models API fails and the annotator loads fallback models
- **THEN** `llm-preference` is available for selection

### Requirement: Non-geometry prelabel candidates remain in the annotation set
The web application SHALL retain non-geometry candidate annotations (such as preference_pair) in the loaded annotation set so accept/discard actions can operate on them, even when the canvas does not draw those types.

#### Scenario: Preference candidates counted
- **WHEN** annotations include preference_pair candidates
- **THEN** the annotator treats them as candidates for accept/discard controls

### Requirement: User can start prelabel for multiple selected tasks
The web application SHALL allow an annotator or admin to select one or more tasks on the project detail page and start a single prelabel job with those task ids.

#### Scenario: Batch prelabel from project detail
- **WHEN** the user selects multiple tasks and runs prelabel with a chosen model
- **THEN** the API is called with those task_ids and a job is created
