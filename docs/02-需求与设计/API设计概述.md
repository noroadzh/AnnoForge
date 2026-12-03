# AnnoForge API 设计概述

| 项 | 内容 |
|----|------|
| 版本 | 0.1 |
| 状态 | Draft |
| 日期 | 2026-11-30 |

本文描述 **主 API（`server/api`）** 与 **ML 服务（`server/ml`）** 的接口边界与资源规划。字段级 OpenAPI 由 FastAPI 生成，归档见 [`openapi/`](./openapi/)。

重新导出：

```bash
server/api/.venv/bin/python server/api/scripts/export_openapi.py
```

## 1. 通用约定

| 项 | 约定 |
|----|------|
| 协议 | HTTPS（本地 HTTP）；JSON |
| 主 API 前缀 | `/api/v1` |
| ML 前缀 | `/v1`（内网） |
| 鉴权 | 主 API：Bearer/Session（实现阶段敲定）；ML：内网或服务间 token |
| 错误 | `{ "code", "message", "details?" }`；HTTP 状态语义化 |
| 分页 | `page` + `page_size` 或 cursor（列表接口统一一种） |
| 幂等 | 创建类写操作支持 `Idempotency-Key`（导入、触发预标注） |

## 2. 主 API 资源地图（`server/api`）

### 2.1 健康与元信息

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 存活（已实现）；不探测依赖 |
| GET | `/ready` | 就绪（探测 DB；附带 Redis 检查，Redis 失败时可为 degraded） |

### 2.2 认证与用户

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/auth/register` | 注册 |
| POST | `/api/v1/auth/login` | 登录 |
| POST | `/api/v1/auth/logout` | 登出（JWT 无状态；客户端丢弃 token） |
| GET | `/api/v1/auth/me` | 当前用户 |

### 2.3 项目与成员

| 方法 | 路径 | 说明 |
|------|------|------|
| GET/POST | `/api/v1/projects` | 列表 / 创建 |
| GET/PATCH | `/api/v1/projects/{id}` | 详情 / 更新 |
| GET/PUT | `/api/v1/projects/{id}/members` | 成员与角色 |
| GET/PUT | `/api/v1/projects/{id}/label-schema` | 标签体系 |

### 2.4 任务与媒体

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/projects/{id}/tasks` | 任务列表（状态筛选） |
| POST | `/api/v1/projects/{id}/tasks/import` | 批量导入（写 MinIO + 元数据） |
| GET | `/api/v1/tasks/{id}` | 任务详情（含媒体访问 URL） |
| PATCH | `/api/v1/tasks/{id}` | 状态变更（提交/驳回等） |

媒体：优先返回 **预签名 GET URL** 或经 API 的流式代理（二选一，ADR 定）。

### 2.5 标注

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/tasks/{id}/annotations` | 获取当前标注（含 candidate） |
| PUT | `/api/v1/tasks/{id}/annotations` | 全量保存（乐观锁 `version`） |
| POST | `/api/v1/tasks/{id}/annotations/accept-prelabel` | 接受预标注候选 |

**Annotation DTO（概念）：**

```json
{
  "id": "uuid",
  "task_id": "uuid",
  "modality": "image|video|text|audio|llm_preference",
  "type": "bbox|polygon|mask|span|classification|preference_pair",
  "label_id": "string",
  "payload": {},
  "source": "human|model",
  "model_name": "yolo-v8|null",
  "status": "draft|candidate|submitted|accepted",
  "version": 3
}
```

`payload` 按 `type` 约定（如 bbox: `{x,y,w,h}` 归一化或像素坐标，实现时统一并文档化）。

### 2.6 预标注任务

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/projects/{id}/prelabel-jobs` | 创建 Job（任务 ID 列表 + 模型适配器 + 参数） |
| GET | `/api/v1/prelabel-jobs/{id}` | 进度与结果摘要 |
| POST | `/api/v1/prelabel-jobs/{id}/retry` | 失败重试 |

### 2.7 WebSocket

| 端点 | 说明 |
|------|------|
| `/api/v1/ws` | 认证后订阅项目/任务事件：`task.updated`、`prelabel.progress`、`prelabel.done` |

## 3. ML 服务 API（`server/ml`）

仅内网调用；**无**项目/用户 CRUD。

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 存活 |
| GET | `/v1/models` | 已注册适配器与能力声明 |
| POST | `/v1/infer` | 单次/小批量推理 |

**Infer 请求（概念）：**

```json
{
  "model": "yolo-v8-detect",
  "inputs": [
    { "media_uri": "s3://bucket/key", "modality": "image" }
  ],
  "params": { "conf": 0.25 }
}
```

**Infer 响应：** 返回与主 API 兼容的 candidate Annotation 列表（不含业务落库）。

## 4. 异步与可靠性

- 预标注：Celery 任务；Job 状态机 `queued → running → succeeded|failed`  
- Worker 调 ML 超时/重试策略可配置  
- 主 API 保存标注使用版本号防丢更新  

## 5. 版本与兼容

- URL 含 `/v1`；破坏性变更升 `/v2` 或协商窗口  
- ML 与 API 的 Annotation schema 变更必须走 OpenSpec，并同步前端类型  

## 6. 实现顺序建议

1. 认证 + projects/tasks + annotations CRUD + MinIO  
2. prelabel-jobs + Celery + ml `/v1/infer`（可先 mock 适配器）  
3. WebSocket 事件  
4. 导出与多模态扩展接口  

## 7. 参考

- [`系统架构设计.md`](./系统架构设计.md)  
- [`需求规格说明.md`](./需求规格说明.md)  
- 代码：`server/api/app/`、`server/ml/`（待建）  
