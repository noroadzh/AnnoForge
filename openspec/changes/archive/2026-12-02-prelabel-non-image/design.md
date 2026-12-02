# Design: prelabel-non-image

`build_infer_input(task, media_bytes|None) -> {media_uri, modality, extra}`:

- `text`: extra.text from meta_json.text; no media required
- `llm_preference`: extra.prompt/response_a/response_b from meta; no media required  
- `image` / `video`: require media bytes → image_b64 (video still opaque bytes for adapters that ignore it)

Worker uses this before HTTP infer.
