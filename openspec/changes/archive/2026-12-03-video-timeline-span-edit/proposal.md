# Proposal: video-timeline-span-edit

## Why

Video MVP has scrub + mark-start/end for `video_span`, but no visual timeline editing or frame step keys. Studio-depth slice 3.

## What Changes

- Simple single-track timeline showing `video_span` blocks
- Drag whole span or endpoints to edit times; click seeks playhead
- ArrowLeft/ArrowRight frame step (Δt = 1/30s)
- Keep existing mark-start/end + canvas geometry

## Capabilities

### Modified Capabilities

- `web-video-annotator`: timeline edit + keyboard frame step

## Impact

- **In scope:** `web/` (videoSpan helpers, VideoTimeline UI, AnnotatorPage wire)
- **Out of scope:** multi-track, object tracking, `server/` schema, OT
