# Design
Reuse `build_yolo_document`; `build_yolo_zip_bytes` packs classes.txt and labels/{safe_stem}.txt. Empty images → empty labels files still ok. Response `application/zip`.
