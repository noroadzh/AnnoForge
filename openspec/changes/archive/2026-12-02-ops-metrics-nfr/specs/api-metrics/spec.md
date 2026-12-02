## ADDED Requirements

### Requirement: Metrics endpoint exposes scrapeable process and job gauges
The main API SHALL expose `GET /metrics` returning Prometheus text exposition that includes an up gauge and counts of prelabel jobs by status when the database is reachable.

#### Scenario: Metrics includes up gauge
- **WHEN** a client calls GET /metrics on a running API
- **THEN** the response is 200 with content-type text and includes `annoforge_up`

#### Scenario: Metrics includes prelabel job status gauges
- **WHEN** prelabel jobs exist and a client calls GET /metrics
- **THEN** the body includes `annoforge_prelabel_jobs` lines labeled by status
