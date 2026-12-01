# api-health Specification

## Purpose
Provides a runnable main API process with a health endpoint so operators and local developers can verify the service is up before business routes exist.

## Requirements

### Requirement: Health endpoint reports service liveness
The main API SHALL expose an HTTP health check that returns a successful response when the process is running, without requiring connected databases or object storage.

#### Scenario: Health check succeeds on running process
- **WHEN** a client sends `GET /health` to a running main API process
- **THEN** the response status is `200`
- **AND** the response body includes a status field indicating the service is healthy

### Requirement: Main API is startable as a local process
The main API package SHALL be startable with a documented local command using the project's FastAPI stack, without requiring Docker or live infrastructure for the health check path.

#### Scenario: Documented local start serves health
- **WHEN** a developer follows the `server/api` README start instructions with dependencies installed
- **THEN** the process listens for HTTP requests
- **AND** `GET /health` succeeds as specified above
