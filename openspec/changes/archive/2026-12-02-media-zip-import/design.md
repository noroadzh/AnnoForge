# Design: media-zip-import

Sync endpoint (annotator+). Use stdlib `zipfile`. Allow extensions: png/jpg/jpeg/gif/webp/bmp/mp4/webm/mov. Skip `__MACOSX`, `.*`, directories. Cap: max 200 members, max 100MB zip body. Modality from extension. Reuse `MediaService.store_bytes` + `TaskService.create`. Response schema `{ created: TaskOut[], skipped: string[] }`.
