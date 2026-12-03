## ADDED Requirements

### Requirement: Observability stack includes Alertmanager starter

The optional observability Compose profile SHALL run Alertmanager and configure Prometheus to send alerts to it so starter rules can be inspected in the Alertmanager UI.

#### Scenario: Prometheus points at Alertmanager

- **WHEN** an operator inspects `deploy/observability/prometheus.yml`
- **THEN** it includes an `alerting.alertmanagers` target for Alertmanager

#### Scenario: Obs compose defines Alertmanager

- **WHEN** an operator inspects `docker-compose.obs.yml`
- **THEN** it defines an `alertmanager` service under the obs profile with a mounted Alertmanager config
