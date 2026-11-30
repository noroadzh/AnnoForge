# server — Python 后端

所有 Python 后端实现放在本目录，不单独建顶层 `ml-service/`。

| 子目录 | 职责 |
|--------|------|
| `api/` | 主 FastAPI：项目/任务/标注/用户、WebSocket、对接 PostgreSQL / Redis / MinIO；Celery worker 入口 |
| `ml/` | 预标注 FastAPI：YOLO / SAM / LLM 等推理；不承载业务 CRUD |

`api` 通过 HTTP 或队列调用 `ml`；共享类型/客户端需要时再引入 `shared/`（按需创建）。
