# Spec Delta

## ADDED Requirements

### Requirement: Fallback models include llm-preference
When the ML models API is unavailable, the web application SHALL include `llm-preference` among the fallback prelabel model options.

#### Scenario: Fallback list has llm-preference
- **WHEN** the models API fails and the annotator loads fallback models
- **THEN** `llm-preference` is available for selection

### Requirement: Non-geometry prelabel candidates remain in the annotation set
The web application SHALL retain non-geometry candidate annotations (such as preference_pair) in the loaded annotation set so accept/discard actions can operate on them, even when the canvas does not draw those types.

#### Scenario: Preference candidates counted
- **WHEN** annotations include preference_pair candidates
- **THEN** the annotator treats them as candidates for accept/discard controls
