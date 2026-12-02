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

## Kubernetes（M4 起步）

清单目录：[`k8s/`](../../k8s/)。构建 `annoforge/{api,ml,web}:dev` 后：

```bash
kubectl apply -k k8s/
```

说明见 [`k8s/README.md`](../../k8s/README.md)。示例 Secret 仅供开发。
