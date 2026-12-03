## ADDED Requirements

### Requirement: Docs describe AnnoForge 1.0 shipped capabilities
Repository docs (README, ops runbook, backlog) SHALL describe OIDC PKCE, mask brush, and platform admin as shipped 1.0 capabilities rather than unfinished MVP/starter stubs.

#### Scenario: Ops runbook is labeled 1.0
- **WHEN** an operator opens `docs/04-运维与运营/运维手册.md`
- **THEN** it is titled as a 1.0 runbook and covers health/metrics/alerts without labeling those shipped features as unfinished MVP
