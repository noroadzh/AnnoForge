# ml-sam-segment Implementation Plan

> **OpenSpec change:** `openspec/changes/ml-sam-segment/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Add `sam-segment` ML adapter (stub polygon from image_b64) and expose it to web model fallback/list.

**Architecture:** Mirror YOLO adapter pattern; emit `ann_type: polygon`; reuse existing worker `image_b64` and web models Select.

**Tech Stack:** `server/ml` FastAPI adapters; existing prelabel UI.

## Global Constraints

- Primary work in `server/ml`; small `web/` fallback update
- CI without real SAM weights
- Verify: `cd server/ml && pytest`；`cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `server/ml/app/adapters/sam.py` | SamSegmentAdapter |
| `server/ml/app/adapters/registry.py` | register |
| `server/ml/pyproject.toml` | optional `[sam]` |
| `server/ml/tests/unit/test_sam_adapter.py` | unit |
| `server/ml/tests/test_infer.py` | API |
| `server/ml/README.md` | docs |
| `web/src/types/prelabel.ts` | fallback models |
| related web tests if needed | |

---

### Task 1: ML adapter (TDD)

- [x] Stub polygon tests + implement + registry
- [x] `pytest` green

### Task 2: Web fallback

- [x] Add sam-segment to fallback
- [x] npm test/build

### Task 3: Docs + checkboxes

- [x] README; tick tasks

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `ml-infer` | 1 |
| `web-prelabel-ui` | 2 |
