# web-llm-preference Specification

## Purpose

Lets annotators create LLM preference tasks and record an A/B/tie choice as a preference_pair annotation.

## Requirements

### Requirement: User can create an llm_preference task with prompt and responses
The web application SHALL allow creating a task with modality llm_preference and prompt plus two response texts stored in task meta.

#### Scenario: Create preference task
- **WHEN** a user creates an llm_preference task with prompt and two responses
- **THEN** the task is available in the annotator with that content

### Requirement: User can choose preferred response
The web application SHALL provide a preference annotator that records a preference_pair annotation with chosen a, b, or tie and saves via the annotations API.

#### Scenario: Choose A
- **WHEN** the user selects response A and saves
- **THEN** the annotation set includes a preference_pair with chosen a
