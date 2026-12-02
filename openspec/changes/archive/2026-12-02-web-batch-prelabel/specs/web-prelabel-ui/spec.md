# Spec Delta: web-prelabel-ui

## ADDED Requirements

### Requirement: User can start prelabel for multiple selected tasks
The web application SHALL allow an annotator or admin to select one or more tasks on the project detail page and start a single prelabel job with those task ids.

#### Scenario: Batch prelabel from project detail
- **WHEN** the user selects multiple tasks and runs prelabel with a chosen model
- **THEN** the API is called with those task_ids and a job is created
