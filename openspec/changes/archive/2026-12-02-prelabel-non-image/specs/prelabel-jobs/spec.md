# Spec Delta: prelabel-jobs

## ADDED Requirements

### Requirement: Prelabel supports text and preference tasks without image bytes
When a prelabel job targets text or llm_preference tasks, the system SHALL call the ML infer API with modality-appropriate extras from task meta and SHALL NOT require image media bytes.

#### Scenario: Text task prelabel with llm-preference
- **WHEN** a prelabel job runs llm-preference on a text task with meta text
- **THEN** the job can succeed and write preference_pair candidates without loading image media
