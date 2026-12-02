# Proposal: web-llm-preference-ui

## Why

F-LLM-01: preference pairs can be stored and stub-prelabeled, but there is no UI to create llm_preference tasks or choose A/B/tie.

## What Changes

- ProjectDetail: create `llm_preference` task with prompt + response_a/b in meta
- `PreferenceAnnotator`: show pair and choose preferred; write `preference_pair`
- AnnotatorPage branch for modality `llm_preference`
- Unit helpers/tests for payload

## Out of Scope

- Ranking lists; export format alignment with a specific eval suite; real LLM calls
