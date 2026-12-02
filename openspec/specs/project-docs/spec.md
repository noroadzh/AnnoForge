# project-docs Specification

## Purpose
Establishes a lifecycle documentation tree under `docs/` so pre-sales, design, delivery, ops, testing, and ADRs have a consistent home and index.

## Requirements

### Requirement: Documentation tree exists with index
The repository SHALL include a `docs/` directory with lifecycle stage folders and a top-level document checklist that lists each folder's purpose.

#### Scenario: Expected folders and checklist present
- **WHEN** a contributor opens the repository `docs/` directory
- **THEN** folders `01-售前与商务`, `02-需求与设计`, `03-交付实施`, `04-运维与运营`, `05-测试`, and `adr` exist
- **AND** file `00-文档清单.md` exists and describes each folder's role

### Requirement: ADR folder documents naming convention
The `docs/adr/` area SHALL include guidance for recording architectural decisions with a consistent naming convention.

#### Scenario: ADR guidance readable
- **WHEN** a contributor opens `docs/adr/`
- **THEN** they can find naming/convention guidance for new ADR entries

### Requirement: Repository documents secret hygiene for local and starter K8s
The project SHALL provide an `.env.example` listing required secrets and ops documentation stating that Compose/K8s demo credentials must be rotated before shared use.

#### Scenario: Env example lists JWT and MinIO keys
- **WHEN** a developer opens `.env.example`
- **THEN** it includes placeholders for JWT secret and MinIO credentials
