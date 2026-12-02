# 04-运维与运营

## 本地 Compose

仓库根目录：

```bash
docker compose up --build
```

| 入口 | 说明 |
|------|------|
| http://localhost:8080 | 前端 SPA（nginx）；`/api`、`/health`、`/ready` 反代到 api |
| http://localhost:8000 | api 直连（调试） |
| http://localhost:8001 | ml 直连 |
| http://localhost:9001 | MinIO console |

WebSocket：浏览器连 `ws(s)://{host}/api/v1/ws`，由 nginx 升级转发到 api。

K8s 清单尚未纳入本仓库（M4）。
