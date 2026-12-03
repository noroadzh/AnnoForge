# Proposal: text-span-from-selection

## Why

Text annotator MVP only accepts numeric start/end offsets. Studio-depth design requires mouse selection → span for usable NER-style labeling (slice 1 of the modalities+collab program).

## What Changes

- Allow creating `span` annotations from a text selection in `TextAnnotator`
- Highlight existing spans inline in the body
- Keep manual offset inputs; no API/schema changes

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `web-text-annotator`: selection-based span creation + inline highlight

## Impact

- **In scope:** `web/` (`TextAnnotator`, `textPayload`, tests)
- **Out of scope:** `server/`；嵌套实体/关系；音频/视频/协作锁（后续切片）；真 LLM / OT
