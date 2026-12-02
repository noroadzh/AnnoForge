# Design: coco-image-dimensions

`image_dims.probe_image_size(bytes) -> (w,h)|None` for PNG IHDR + JPEG SOF. Media upload/zip merge into meta. COCO: `int(meta.width/height)` when positive.
