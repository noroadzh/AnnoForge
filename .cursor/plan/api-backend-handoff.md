# api-backend-handoff

后端交付切片：成员角色、导出、`/ready`、WebSocket、Compose。前端暂缓。

## 范围

1. 成员 CRUD + viewer/annotator/admin 写路径鉴权
2. `GET /api/v1/projects/{id}/export/annotations`
3. `GET /ready`（DB 探测）
4. `WS /api/v1/ws?token=` + annotation/prelabel 广播
5. 根目录 `docker-compose.yml` + api/ml Dockerfile
6. 测试、OpenSpec 归档、推送

## 状态

- [x] 实现与测试（`tests/test_handoff.py` + unit roles/hub）
- [x] README / Compose 文档
- [x] OpenSpec archive + push
