# Design: text-span-from-selection

## Context

- Parent design: `docs/superpowers/specs/2026-12-03-studio-depth-modalities-collab-design.md` §2
- Current UI: `TextAnnotator` shows plain paragraph + numeric span inputs
- Offsets are JS string indices (`text.slice`), already used by list excerpt

## Goals / Non-Goals

**Goals:** Selection → `makeSpan`; inline highlight; readOnly safe; unit tests for offset/split helpers.

**Non-Goals:** Nested entities, relations, server changes, floating toolbar complexity (use explicit button).

## Decisions

1. **Add span from selection** via button (reads `window.getSelection()` relative to body root), not auto-add on mouseup — clearer undo and fewer accidental spans.
2. **Highlight** via `splitTextBySpans(text, spans)` → array of `{ text, spanIndex? }` rendered as nested elements; body root remains one container for selection mapping.
3. **offsetsFromSelection(root, selection)`** maps Range to `[start,end)` against `root.textContent` / known `text` prop; reject if selection outside root or empty.
4. Manual inputs remain.

## Risks

- Highlight DOM vs Range mismatch → compute offsets against the logical `text` prop and a stable single text node strategy, or map via TreeWalker; lock with unit tests.

## Migration

None.
