# project-docs Specification

## Purpose

Provide a lifecycle docs tree under `docs/` so pre-sales, design, delivery, ops, test, and ADR have a consistent home and index.

## Requirements

### Requirement: Docs tree exists with an index
The repository SHALL contain a `docs/` directory with lifecycle stage folders and a top-level document index describing each folder's role.

#### Scenario: Expected folders and index present
- **WHEN** a contributor opens the repository `docs/` directory
- **THEN** folders `01-售前与商务`, `02-需求与设计`, `03-交付实施`, `04-运维与运营`, `05-测试`, and `adr` exist
- **AND** file `00-文档清单.md` exists and describes each folder's responsibility

### Requirement: ADR folder documents naming conventions
The `docs/adr/` area SHALL include guidance for recording architecture decisions under a consistent naming convention.

#### Scenario: Readable ADR guidance
- **WHEN** a contributor opens `docs/adr/`
- **THEN** they can find naming/convention guidance for adding ADR entries

### Requirement: Repo docs cover secret hygiene for local and starter K8s
The project SHALL provide a `.env.example` listing required secrets and document in ops docs that Compose/K8s demo credentials must be rotated before shared use.

#### Scenario: Env example lists JWT and MinIO secrets
- **WHEN** a developer opens `.env.example`
- **THEN** it includes placeholders for the JWT secret and MinIO credentials

### Requirement: Ops runbook documents probes metrics and alerts
The repository SHALL provide an ops runbook under `docs/04-运维与运营/` covering health/ready/metrics, starter alerts, and pointers to secrets/backup practices.

#### Scenario: Runbook is discoverable from docs index
- **WHEN** a contributor opens `docs/00-文档清单.md` and the ops section
- **THEN** the ops runbook is listed or linked and the OpenAPI archive checklist item is marked done
