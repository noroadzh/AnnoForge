# O5 Real LLM preference plan

> OpenSpec: `openspec/changes/llm-preference-real/`  
> ADR: `docs/adr/0010-llm-preference-real.md` (supersedes stub-only 0008 for real path)

**Goal:** `llm-preference` adapter supports `mode=real` when `LLM_*` env set; stub remains default.

**Done:** `server/ml/app/adapters/llm.py` real HTTP path; env documented in `.env.example`.
