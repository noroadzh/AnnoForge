# Spec Delta: web-prelabel-ui

## ADDED Requirements

### Requirement: Fallback models include sam-segment
When the ML models API is unavailable, the web application SHALL include `sam-segment` among the fallback prelabel model options alongside mock and yolo entries.

#### Scenario: Fallback list has sam
- **WHEN** the models API fails and the annotator loads fallback models
- **THEN** `sam-segment` is available for selection
