# Design
`extract_poster_frame(bytes) -> bytes` in `prelabel_infer_input.py`. Magic-number image passthrough; else `ffmpeg -i pipe:0 -frames:v 1 -f image2pipe -vcodec mjpeg pipe:1`. `build_infer_input` for video uses extracted frame with modality `image` + `extra.source_modality=video`.
