# Proposal: video-span-annotator
## Why
F-VID-01 requires interval annotation; only point-in-time geometry exists.
## What Changes
`ann_type: video_span` payload `{t_start,t_end}`; Annotator UI for video to add/edit spans; persist via annotations API.
## Non-Goals
Multi-track editor; frame-accurate scrubbing rewrite.
