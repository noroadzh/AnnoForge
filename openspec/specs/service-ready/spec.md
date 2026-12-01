# service-ready Specification

## Purpose

Exposes a readiness probe that verifies the API can reach its database before receiving traffic.

## Requirements

### Requirement: Ready endpoint reflects database connectivity
The system SHALL expose GET /ready that returns success when the database is reachable and an error status when it is not.

#### Scenario: Ready succeeds with database
- **WHEN** the API database is available and a client calls GET /ready
- **THEN** the response status is 200
