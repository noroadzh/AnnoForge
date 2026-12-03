# Text span from selection Implementation Plan

> **OpenSpec:** [`openspec/changes/text-span-from-selection/`](../../openspec/changes/text-span-from-selection/)  
> **Design:** [`docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md`](../../docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md) §2  
> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Let annotators create text `span`s from mouse selection and see existing spans highlighted in the body.

**Architecture:** Pure helpers map DOM selection → `[start,end)` and split text for highlight segments; `TextAnnotator` renders segments and an “Add span from selection” button. Manual offset inputs stay. No server changes.

**Tech Stack:** React + TypeScript + Vitest + Ant Design (existing).

## Global Constraints

- Offsets are JS UTF-16 string indices matching `text.slice` / existing `makeSpan`
- `readOnly` must block new spans from selection
- Do not change `server/` or annotation schema
- Nested entities / relations out of scope

---

### Task 1: `splitTextBySpans` helper

**Files:**
- Modify: `web/src/features/annotation/textPayload.ts`
- Test: `web/src/features/annotation/textPayload.test.ts`

**Interfaces:**
- Produces: `splitTextBySpans(text: string, spans: { start: number; end: number }[]): { text: string; span: boolean }[]`

- [x] **Step 1: Write the failing test**
- [x] **Step 2: Run test to verify it fails**
- [x] **Step 3: Write minimal implementation**
- [x] **Step 4: Run test to verify it passes**
- [x] **Step 5: Commit** (skipped until user asks)

---

### Task 2: `offsetsFromSelection` helper

**Files:**
- Modify: `web/src/features/annotation/textPayload.ts` (or add `textSelection.ts` + re-export)
- Test: `web/src/features/annotation/textPayload.test.ts`

**Interfaces:**
- Produces: `offsetsFromSelection(root: Node, selection: Selection | null): { start: number; end: number } | null`

- [x] **Step 1: Write the failing test**

Use jsdom: create a `div` with text node `"hello world"`, select range covering `"world"` (indices 6–11), assert `{ start: 6, end: 11 }`. Assert `null` for empty selection / outside root.

- [x] **Step 2: Run test — expect FAIL**

- [x] **Step 3: Implement**

If no range or collapsed → `null`. If anchor/focus not inside `root` → `null`. Compute offsets via walking text nodes under `root` (or `root.textContent` prefix lengths). Ensure `start < end` (swap if needed).

- [x] **Step 4: Run test — expect PASS**

- [x] **Step 5: Commit** (if requested)

---

### Task 3: Wire `TextAnnotator` UI

**Files:**
- Modify: `web/src/features/annotation/TextAnnotator.tsx`
- Test: optional thin test or rely on helpers; keep manual inputs

**Interfaces:**
- Consumes: `splitTextBySpans`, `offsetsFromSelection`, `makeSpan`

- [x] **Step 1: Render body from segments**

Replace plain `{text}` with mapped segments; span segments get background (e.g. `#fff1b8`). Attach `ref` to the paragraph/container.

- [x] **Step 2: Add button**

「Add span from selection」: if `readOnly` disabled; else `offsetsFromSelection(ref.current, window.getSelection())` → validate `end <= text.length` → `onChange([...items, makeSpan(labelId, start, end)])`.

- [x] **Step 3: Manual regression**

Keep start/end Inputs + Add span.

- [x] **Step 4: Run** `cd web && npm test -- textPayload` (and full `npm test` if quick)

Expected: all green

- [x] **Step 5: Commit** (if requested)

---

## Verify

```bash
cd web && npm test -- textPayload
```

OpenSpec tasks in `openspec/changes/text-span-from-selection/tasks.md` should be checked off after apply; then archive.
