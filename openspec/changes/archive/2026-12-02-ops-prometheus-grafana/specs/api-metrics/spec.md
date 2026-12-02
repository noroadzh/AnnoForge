## ADDED Requirements

### Requirement: Ops docs provide a Prometheus scrape path for API metrics
The project SHALL document and ship a starter Prometheus configuration that scrapes the main API `/metrics` endpoint, optionally with Grafana.

#### Scenario: Prometheus config targets api metrics
- **WHEN** an operator inspects the observability Prometheus config
- **THEN** it includes a scrape job for the API metrics path
