# web-prelabel-ws Implementation Plan

> **OpenSpec change:** `openspec/changes/web-prelabel-ws/`  
> **For agentic workers:** REQUIRED SUB-SKILL: subagent-driven-development or executing-plans.

**Goal:** Annotator prelabel trigger/accept + project WebSocket notifications/refresh (slice C).

**Architecture:** `prelabelStore` creates/polls jobs; `useProjectSocket` subscribes with JWT; AnnotatorPage buttons + candidate stroke styling; poll + WS both can complete UX.

**Tech Stack:** Existing web + native WebSocket; Ant `message`/`notification`.

## Global Constraints

- `web/` only; model default `mock-detect`
- No server changes; YAGNI: WS only on AnnotatorPage first
- Verify: `cd web && npm test && npm run build`

## File map

| Path | Role |
|------|------|
| `web/src/api/prelabel.ts` | create/get/retry/accept helpers |
| `web/src/stores/prelabelStore.ts` | job state + poll |
| `web/src/realtime/projectSocket.ts` | WS connect/subscribe/parse |
| `web/src/realtime/useProjectSocket.ts` | React hook |
| `web/src/pages/AnnotatorPage.tsx` | UI wiring |
| `web/src/features/annotation/*` | candidate style |
| `web/vite.config.ts` | `ws: true` on `/api` |

---

### Task 1: Prelabel API + store (TDD)

- [x] Types + `createJob` / `getJob` / `acceptPrelabel`
- [x] Store tests: create sets job; poll marks succeeded
- [x] `npm test` pass

### Task 2: WS helper (TDD)

- [x] Parse `prelabel.done` / `annotation.updated`
- [x] Hook connects to `ws://${host}/api/v1/ws?token=`
- [x] Vite proxy `ws: true`

### Task 3: Annotator UI

- [x] Run / Accept / status text; candidate dashed stroke
- [x] On events → toast + `annotationStore.load` when task matches
- [x] README + OpenSpec checkboxes
- [x] `npm test && npm run build`

## Spec coverage

| Capability | Tasks |
|------------|-------|
| `web-prelabel-ui` | 1, 3 |
| `web-realtime-ui` | 2, 3 |
