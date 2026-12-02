# Spec Delta

## ADDED Requirements

### Requirement: Models list includes llm-preference
The ML service SHALL list an `llm-preference` model and MAY include stub mode metadata.

#### Scenario: List includes llm-preference
- **WHEN** a client calls the models endpoint
- **THEN** the response includes an `llm-preference` entry

### Requirement: LLM preference stub returns preference_pair candidates
The ML service SHALL accept infer requests for `llm-preference` and return candidate annotations with `ann_type` preference_pair and a payload containing pairwise preference fields, without writing to the business database.

#### Scenario: Stub llm preference infer
- **WHEN** a client posts infer with model `llm-preference`
- **THEN** the response contains one or more preference_pair annotation DTOs
- **AND** the service does not write business DB records
