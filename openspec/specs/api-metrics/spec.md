# api-metrics Specification

## Purpose

Expose scrapable Prometheus metrics from the main API and document the observability scrape/alert starter path.

## Requirements

### Requirement: Metrics endpoint exposes process and job gauges
The main API SHALL expose `GET /metrics` returning Prometheus text format; when the database is reachable, include an up gauge and prelabel job counts by status.

#### Scenario: Metrics include up gauge
- **WHEN** a client calls GET /metrics on a running API
- **THEN** the response is 200, text content-type, and includes `annoforge_up`

#### Scenario: Metrics include prelabel job status gauges
- **WHEN** prelabel jobs exist and a client calls GET /metrics
- **THEN** the body includes `annoforge_prelabel_jobs` lines labeled by status

### Requirement: Ops docs provide Prometheus scrape path for API metrics
The project SHALL document and provide a starter Prometheus configuration that scrapes the main API `/metrics` endpoint, optionally with Grafana.

#### Scenario: Prometheus config targets API metrics
- **WHEN** an operator inspects the observability Prometheus config
- **THEN** it includes a scrape job for the API metrics path

### Requirement: Prometheus config loads starter alert rules
The project SHALL load a Prometheus alert rules file from the observability config that covers API process down and prelabel failed accumulation.

#### Scenario: Config references rule_files
- **WHEN** an operator inspects `deploy/observability/prometheus.yml`
- **THEN** it includes `rule_files` pointing at the co-located alerts file

#### Scenario: Rules cover down and failed
- **WHEN** an operator opens the alert rules file
- **THEN** it defines alerts named `AnnoForgeApiDown` and `AnnoForgePrelabelFailed`

### Requirement: Observability stack includes Alertmanager starter
The optional observability Compose profile SHALL run Alertmanager and configure Prometheus to send alerts to it so starter rules can be inspected in the Alertmanager UI.

#### Scenario: Prometheus points at Alertmanager
- **WHEN** an operator inspects `deploy/observability/prometheus.yml`
- **THEN** it includes an `alerting.alertmanagers` target for Alertmanager

#### Scenario: Obs compose defines Alertmanager
- **WHEN** an operator inspects `docker-compose.obs.yml`
- **THEN** it defines an `alertmanager` service under the obs profile with a mounted Alertmanager config
