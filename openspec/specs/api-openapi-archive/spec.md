# api-openapi-archive Specification

## Purpose

Keep regenerable field-level OpenAPI JSON snapshots for the main API and ML services under versioned docs.

## Requirements

### Requirement: Main API OpenAPI snapshot is archived
The repository SHALL provide a field-level OpenAPI JSON snapshot for the main API under `docs/02-需求与设计/openapi/`.

#### Scenario: Snapshot includes health and API paths
- **WHEN** a contributor opens the archived main API OpenAPI file
- **THEN** the file is valid JSON and its `paths` include `/health` and at least one `/api/v1/` path

### Requirement: ML OpenAPI snapshot is archived
The repository SHALL archive an OpenAPI JSON snapshot for the ML service in the same directory.

#### Scenario: ML snapshot includes infer path
- **WHEN** a contributor opens the archived ML OpenAPI file
- **THEN** the file is valid JSON and its `paths` include `/health` and `/v1/infer`

### Requirement: OpenAPI snapshots are regenerable
The project SHALL provide a script entrypoint that regenerates the archived OpenAPI snapshots from the current FastAPI apps.

#### Scenario: Export script writes both snapshots
- **WHEN** a developer runs the documented export command
- **THEN** the script writes both main API and ML OpenAPI JSON files successfully
