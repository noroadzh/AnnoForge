# Proposal

## Why

核心域已可人工标注，但缺少 AI 预标注编排。需要落地 PreLabelJob + Celery 与 `server/ml` Mock 推理，打通异步预标注链路。

## What Changes

- `server/ml`：FastAPI（`/health`、`/v1/models`、`/v1/infer`）+ Mock 适配器（固定 bbox）
- `server/api`：PreLabelJob 模型与创建/查询/重试 API；Celery 任务调 ML 并写入 candidate 标注
- 测试：Celery eager 模式，可不依赖真实 Redis；httpx 调通或 mock ML

**In scope:** `server/api/`、`server/ml/`  
**Out of scope:** 真实 YOLO/SAM、WebSocket 推送、前端、真实 MinIO

## Capabilities

### New Capabilities

- `prelabel-jobs`: 预标注 Job 生命周期与异步执行
- `ml-infer`: ML 服务推理与模型声明（含 mock）

### Modified Capabilities

- （无强制修改既有主规格文字；候选标注沿用 task-annotation 行为）

## Impact

- 新增 celery、httpx（api）；ml 独立包
- 新表 `prelabel_jobs`；Alembic 迁移
