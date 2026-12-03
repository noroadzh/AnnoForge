# Proposal: obs-alertmanager

## Why

Optional enhancement O1: starter Prometheus alert rules exist but have no Alertmanager to route/view notifications outside the Prometheus Alerts tab.

## What Changes

- Add Alertmanager to obs Compose profile
- Wire Prometheus `alerting.alertmanagers`
- Document `:9093` in ops runbook
- Config-level unit tests

## Capabilities

### Modified Capabilities

- `api-metrics`: observability stack includes Alertmanager starter

## Impact

- **In scope:** `deploy/observability/`, `docker-compose.obs.yml`, ops docs, pytest config asserts
- **Out of scope:** real SMTP (O3), HA AM, changing alert expressions, `web/` / business API
