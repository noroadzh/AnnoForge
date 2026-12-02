# Proposal: web-video-annotator

## Why

SRS F-VID-01 needs video frame/interval annotation. Default MVP: scrub timeline, annotate current frame with existing geometry tools; store time `t` on payloads.

## What Changes

- Video modality annotator: HTML5 video + time scrubber + Fabric on current frame
- Geometry payloads may include `t` (seconds); canvas shows shapes near current time
- Upload accept video; create task already supports modality video
- Helpers/tests for time tagging / filtering

## Out of Scope

- Multi-track timelines; keyframe interpolation; full interval editing UI; audio
