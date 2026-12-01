# Proposal

## Why

后端 M1 主干已具备，但缺成员角色、导出、就绪探针、基础实时事件与 Compose，不足以作为「后端交付、前端联调」的完整服务面。

## What Changes

- 项目成员：按 email 添加/列表/改角色/移除；角色 admin|annotator|viewer；写操作权限校验
- 项目标注 JSON 导出
- `GET /ready` 探测数据库
- WebSocket：订阅项目事件（annotation.updated / prelabel.done）
- 根目录 Docker Compose：postgres、redis、minio、api、worker、ml

**In scope:** `server/api/`、`server/ml/`（compose 引用）、根 `docker-compose.yml` / Dockerfiles  
**Out of scope:** 真实 YOLO/SAM、前端、复杂 OT 协作、审计日志中台

## Capabilities

### New Capabilities

- `project-members`: 成员与角色管理及写权限
- `annotation-export`: 项目标注导出
- `service-ready`: 就绪探针
- `realtime-events`: 基础 WebSocket 事件
- `local-compose`: Compose 本地编排（行为：文档+可启动栈；规格侧重可启动与健康）

### Modified Capabilities

- （无）

## Impact

- 新路由与权限分支；websockets 依赖；Docker 相关文件
