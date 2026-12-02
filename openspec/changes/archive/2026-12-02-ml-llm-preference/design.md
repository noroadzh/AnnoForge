# Design

## Context

YOLO/SAM adapters exist. Canvas drops unknown ann_types today.

## Goals / Non-Goals

**Goals:** Stub adapter + storeable candidates + Accept/Discard visibility.

**Non-Goals:** Real LLM, preference editor UI, Fabric drawing for preference.

## Decisions

1. Stub always (`mode=stub`); image_b64 optional.
2. Opaque passthrough in fromApiItem; merge opaque on canvas onChange/save.

## Open Questions

- None.
