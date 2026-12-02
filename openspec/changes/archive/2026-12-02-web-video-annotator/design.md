# Design: web-video-annotator

`AnnotatorPage` branches on `modality === "video"`. Media URL from existing task media endpoint feeds `<video>`. On seek/pause, draw current frame into Fabric backdrop. Geometry tools unchanged; onChange/export stamp `t = video.currentTime` onto geometry payloads. Display filter: `|payload.t - currentTime| <= 0.05` OR missing `t` treated as always visible. Upload: `accept="image/*,video/*"` and set modality from file type in batch upload API client if needed.
