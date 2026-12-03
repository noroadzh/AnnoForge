# media-upload-serve 实现计划

> **OpenSpec 变更：** `openspec/changes/media-upload-serve/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 经鉴权的任务媒体下载 + 项目上传 UI + 标注员加载已存媒体。

**架构：** 扩展 `MediaService` 增加读取能力；在 tasks/media 下新增 GET 路由；Web 在项目详情页 Upload；标注员以 Bearer 拉取媒体 → blob URL。

**技术栈：** 现有 FastAPI/Starlette responses；Ant Upload；fetch + object URLs。

## 全局约束

- 仅改动范围内 `server/api` + `web`
- 优先流式传输；测试用 local backend
- 验证：`cd server/api && pytest -q`（相关）及 `cd web && npm test && npm run build`

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/api/app/services/media_service.py` | `read_bytes` |
| `server/api/app/api/routes/media.py` or tasks | GET media |
| `server/api/tests/...` | auth/missing/ok |
| `web/src/api/media.ts` | upload + getMediaBlobUrl |
| `web/src/features/annotation/imageUrl.ts` | resolution order |
| `web/src/pages/ProjectDetailPage.tsx` | Upload |
| `web/src/pages/AnnotatorPage.tsx` | blob backdrop |

---

### Task 1: 后端读取

- [x] TDD `read_bytes` local
- [x] 路由 + API 测试 200/403/404

### Task 2: 前端

- [x] media API 辅助函数 + 解析顺序测试
- [x] Upload UI + 标注员 blob 加载 + revoke

### Task 3: 文档

- [x] README 说明；OpenSpec 复选框

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `task-media-access` | 1 |
| `web-media-upload` | 2 |
| `web-annotator-bbox` (modified) | 2 |