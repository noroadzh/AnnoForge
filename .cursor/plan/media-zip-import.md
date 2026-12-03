# media-zip-import 实现计划

> **OpenSpec:** `openspec/changes/media-zip-import/`

**目标：** F-PRJ-02 服务端 zip 批量导入。

## 文件

- `server/api/app/services/zip_import.py` (or media_service method)
- `server/api/app/api/routes/media.py`
- `server/api/app/api/schemas/media.py`
- `server/api/tests/test_media_zip.py`
- `web/` thin upload optional

## 步骤

- [x] TDD API zip 导入
- [x] 实现
- [x] Web 按钮
- [x] 验证；archive；push