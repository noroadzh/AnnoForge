# local-compose Specification

## Purpose

Documents and provides Docker Compose definitions so the API, worker, ML service, and dependencies can be started together for local integration.

## Requirements

### Requirement: Compose file defines core backend services
The repository SHALL include a Docker Compose file defining postgres, redis, minio, api, worker, and ml services with healthchecks where applicable.

#### Scenario: Compose file present
- **WHEN** a developer inspects the repository root
- **THEN** a docker-compose.yml exists listing api, worker, ml, postgres, redis, and minio
