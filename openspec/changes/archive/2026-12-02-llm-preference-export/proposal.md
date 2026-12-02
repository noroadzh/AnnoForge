# Proposal: llm-preference-export
## Why
SRS §9 and F-PRJ-04/F-LLM-01 need a documented preference export beyond canvas-only storage.
## What Changes
`GET .../export/preferences` JSON with pair/rank rows; Settings export button; audit `export.preferences`.
## Non-Goals
Full HF/Anthropic eval suite alignment.
