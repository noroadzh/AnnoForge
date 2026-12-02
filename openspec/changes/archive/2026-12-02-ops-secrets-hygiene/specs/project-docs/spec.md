## ADDED Requirements

### Requirement: Repository documents secret hygiene for local and starter K8s
The project SHALL provide an `.env.example` listing required secrets and ops documentation stating that Compose/K8s demo credentials must be rotated before shared use.

#### Scenario: Env example lists JWT and MinIO keys
- **WHEN** a developer opens `.env.example`
- **THEN** it includes placeholders for JWT secret and MinIO credentials
