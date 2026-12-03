# Tasks: text-span-from-selection

## 1. Pure helpers (TDD)

- [x] 1.1 Add failing tests for `splitTextBySpans` and `offsetsFromSelection` in `web/src/features/annotation/textPayload.test.ts` (or sibling test file)
- [x] 1.2 Implement helpers in `web/src/features/annotation/textPayload.ts` (or `textSelection.ts` if cleaner)
- [x] 1.3 Green unit tests

## 2. TextAnnotator UI

- [x] 2.1 Render body via highlight segments; keep `pre-wrap` container ref
- [x] 2.2 Add 「Add span from selection」 button wired to selection → `makeSpan` → `onChange`
- [x] 2.3 Honor `readOnly`; keep manual start/end inputs

## 3. Plan + verify

- [x] 3.1 Ensure `.cursor/plan/text-span-from-selection.md` links this OpenSpec and is checked off
- [x] 3.2 `cd web && npm test -- textPayload` (and related) green
