# Proposal: prelabel-video-frame

## Why
Video tasks currently feed raw container bytes as `image_b64`, so YOLO/SAM cannot usefully prelabel video.

## What Changes
Extract a poster frame (JPEG/PNG passthrough or ffmpeg first frame) before infer; map video→image modality for ML adapters; clear error if neither works. Reject audio-as-image.

## Non-Goals
Multi-frame sampling, audio spectrogram prelabel, bundling ffmpeg binary.
