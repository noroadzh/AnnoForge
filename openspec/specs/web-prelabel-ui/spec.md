# web-prelabel-ui Specification

## Purpose

Lets annotators start a prelabel job for the current task, observe completion, review model candidates on the canvas, and accept them into human annotations via the existing API.

## Requirements

### Requirement: User can start a prelabel job for the current task
The web application SHALL allow an authenticated user on the annotator page to create a prelabel job targeting the current task with a default mock model identifier supported by the backend.

#### Scenario: Start job
- **WHEN** the user starts prelabel on an open task
- **THEN** the application creates a prelabel job and shows its status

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
