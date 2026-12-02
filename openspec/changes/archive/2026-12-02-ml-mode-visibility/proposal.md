# Proposal: ml-mode-visibility

## Why
F-ML-04 stub/real is unclear in UI/ops docs; operators cannot tell if YOLO/SAM are real.

## What Changes
- Compose/docs: `YOLO_WEIGHTS` / `SAM_WEIGHTS` env notes
- Annotator Alert when selected model `mode=stub`
- Spec: models list exposes mode

## Non-Goals
Real LLM weights; forcing ultralytics in CI.
