# Proposal: prelabel-non-image

## Why

Prelabel worker always loads media as `image_b64`, so text / llm_preference jobs fail. F-ML-04 adapters already support non-image modalities.

## What Changes

- Worker builds infer `extra` by modality: text/meta for text & llm_preference; image_b64 only for image (and video when media present)
- Unit test for extra builder; API/integration path for text prelabel with llm-preference
- Clarify stub/real in ml README (already mostly there)

## Out of Scope

- Real LLM weights; video frame extraction for YOLO
