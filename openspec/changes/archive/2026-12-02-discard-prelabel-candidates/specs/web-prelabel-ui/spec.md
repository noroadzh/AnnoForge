# Spec Delta

## ADDED Requirements

### Requirement: User can discard prelabel candidates
The web application SHALL provide an action that calls the discard-prelabel API for the current task and then reloads annotations so discarded candidates no longer appear.

#### Scenario: Discard updates annotations
- **WHEN** the user triggers discard candidates on a task that has candidates
- **THEN** the application calls discard-prelabel and refreshes the annotation set
