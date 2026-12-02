# api-metrics Specification

## Purpose
TBD - created by archiving change ops-metrics-nfr. Update Purpose after archive.

## Requirements

### Requirement: Metrics endpoint exposes scrapeable process and job gauges
The main API SHALL expose `GET /metrics` returning Prometheus text exposition that includes an up gauge and counts of prelabel jobs by status when the database is reachable.

#### Scenario: Metrics includes up gauge
- **WHEN** a client calls GET /metrics on a running API
- **THEN** the response is 200 with content-type text and includes `annoforge_up`

#### Scenario: Metrics includes prelabel job status gauges
- **WHEN** prelabel jobs exist and a client calls GET /metrics
- **THEN** the body includes `annoforge_prelabel_jobs` lines labeled by status

### Requirement: Ops docs provide a Prometheus scrape path for API metrics
The project SHALL document and ship a starter Prometheus configuration that scrapes the main API `/metrics` endpoint, optionally with Grafana.

#### Scenario: Prometheus config targets api metrics
- **WHEN** an operator inspects the observability Prometheus config
- **THEN** it includes a scrape job for the API metrics path
