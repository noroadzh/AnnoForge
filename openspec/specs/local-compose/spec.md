# local-compose Specification

## Purpose

Documents and provides Docker Compose definitions so the API, worker, ML service, and dependencies can be started together for local integration.

## Requirements

### Requirement: Compose file defines core backend services
The repository SHALL include a Docker Compose file defining postgres, redis, minio, api, worker, and ml services with healthchecks where applicable.

#### Scenario: Compose file present
- **WHEN** a developer inspects the repository root
- **THEN** a docker-compose.yml exists listing api, worker, ml, postgres, redis, and minio

### Requirement: Compose includes web frontend behind nginx
The Docker Compose stack SHALL include a web service that serves the built SPA and reverse-proxies API routes (including WebSocket) to the api service.

#### Scenario: Web service defined
- **WHEN** a developer inspects docker-compose.yml
- **THEN** a web service exists that builds from web/ and exposes an HTTP port for the SPA and /api proxy
