# Spec Delta: web-prelabel-ui

## MODIFIED Requirements

### Requirement: User can start a prelabel job for the current task
The web application SHALL allow an authenticated user on the annotator page to create a prelabel job targeting the current task with a **user-selected** model from the available models list (falling back to known defaults such as `mock-detect` and `yolo-detect` when the models API is unavailable).

#### Scenario: Start job with selected model
- **WHEN** the user selects a model and starts prelabel on an open task
- **THEN** the application creates a prelabel job using that model id and shows its status

## ADDED Requirements

### Requirement: User can retry a failed prelabel job
The web application SHALL show the job error when a prelabel job fails and SHALL offer a retry action that calls the existing retry API.

#### Scenario: Retry after failure
- **WHEN** a prelabel job for the open task reaches failed status
- **THEN** the application displays the error and allows the user to retry the job
