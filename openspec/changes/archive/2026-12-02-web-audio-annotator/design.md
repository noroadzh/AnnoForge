# Design: web-audio-annotator

`ann_type: audio_span`, payload `{ start, end }` seconds. Decode AudioBuffer via Web Audio API for peak waveform on canvas. Media URL from task media endpoint. Create/upload already supports modality string; extend `modalityForUploadFile` for audio/*.
