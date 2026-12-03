# video-prelabel-current-frame 实现计划

> **OpenSpec：** `openspec/changes/video-prelabel-current-frame/`  
> **设计：** `docs/superpowers/specs/2026-12-03-video-prelabel-current-frame-design.md`

**目标：** 视频按 currentTime 抽帧预标并 stamp `payload.t`。

## 文件

- `server/api/app/services/prelabel_infer_input.py` — `extract_frame_at`
- `server/api/workers/tasks_prelabel.py` — times + stamp
- `server/api/tests/unit/test_prelabel_infer_input.py`
- `web/src/api/prelabel.ts` / `prelabelStore.ts` / `AnnotatorPage.tsx`

## 步骤

- [ ] TDD API 抽帧
- [ ] Worker stamp t
- [ ] Web params
- [ ] 测试全绿 + 勾选 tasks
