## ADDED Requirements

### Requirement: Prometheus config loads starter alert rules

The project SHALL load a Prometheus alert rules file from the observability config that covers API process down and prelabel failed accumulation.

#### Scenario: Config references rule_files

- **WHEN** an operator inspects `deploy/observability/prometheus.yml`
- **THEN** it includes `rule_files` pointing at the co-located alerts file

#### Scenario: Rules cover down and failed

- **WHEN** an operator opens the alert rules file
- **THEN** it defines alerts named `AnnoForgeApiDown` and `AnnoForgePrelabelFailed`
