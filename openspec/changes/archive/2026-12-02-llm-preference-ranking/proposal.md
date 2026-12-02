# Proposal: llm-preference-ranking
## Why
F-LLM-01 includes ranking, not only pairwise.
## What Changes
`preference_rank` ann_type with ordered `order: ["response_a","response_b",...]`; ranking UI when meta has response_a/b (and optional c); coexist with pair choice.
## Non-Goals
N-way ML prelabel ranking.
