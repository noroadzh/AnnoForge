# 04-运维与运营

日常排查与告警释义见 **[运维手册.md](./运维手册.md)**。

## 本地 Compose

仓库根目录：

```bash
docker compose up --build
```

| 入口 | 说明 |
|------|------|
| http://localhost:8080 | 前端 SPA（nginx）；`/api`、`/health`、`/ready`、`/metrics` 反代到 api |
| http://localhost:8000 | api 直连（调试） |
| http://localhost:8001 | ml 直连 |
| http://localhost:9001 | MinIO console |

WebSocket：浏览器连 `ws(s)://{host}/api/v1/ws`，由 nginx 升级转发到 api。

## 探针与指标（NFR）

| 端点 | 用途 |
|------|------|
| `GET /health`（api / ml） | 存活；不依赖 DB |
| `GET /ready`（api） | 就绪：DB 必需；Redis 不可达时 `degraded` 仍 200 |
| `GET /metrics`（api） | Prometheus 文本：`annoforge_up`、`annoforge_prelabel_jobs{status=…}` |
| `GET /api/v1/prelabel-jobs/{id}` | 异步预标注 Job 追踪（状态 / progress / error） |

NFR 对照（诚实收口）：

| ID | 状态 | 说明 |
|----|------|------|
| NFR-01 | 满足（阶段） | 预算 `IMAGE_OPEN_BUDGET_MS=3000`；`npm test -- imageOpenBudget` 覆盖 decode 路径；全页 E2E 仍可选 |
| NFR-02 | 满足 | 预标注走 Celery，不阻塞标注读写 |
| NFR-03 | 满足（阶段） | api 与 ml 分进程；Compose/K8s 可独立扩副本；health/ready |
| NFR-04 | 满足（阶段） | JWT 鉴权；密钥经环境变量；MinIO 受控；见下方密钥清单 |
| NFR-05 | 满足 | `web/` + `server/` 分离 |
| NFR-06 | 满足（阶段） | Job GET；`/metrics`；可选 Prometheus+Grafana（见下方） |
| NFR-07 | 满足 | MinIO S3 API |

## 可观测起步（Prometheus + Alertmanager + Grafana）

配置目录：[`deploy/observability/`](../../deploy/observability/)。告警释义见 [运维手册.md](./运维手册.md)。

```bash
docker compose -f docker-compose.yml -f docker-compose.obs.yml --profile obs up -d
```

| 入口 | 说明 |
|------|------|
| http://localhost:9090 | Prometheus（已 scrape `api:8000/metrics`；规则 + 转发 AM） |
| http://localhost:9093 | Alertmanager（起步无外发通知；UI 查 firing） |
| http://localhost:3000 | Grafana（默认 `admin`/`admin`；匿名 Viewer 开） |

Explore 查询示例：`annoforge_up`、`annoforge_prelabel_jobs`。生产请关闭匿名登录并改密码。

## 密钥卫生（NFR-04）

1. 复制仓库根 [`.env.example`](../../.env.example) → `.env`，填入 **非默认** JWT / DB / MinIO 口令。
2. `docker-compose.yml` 与 `k8s/secret.dev.yaml` 中的口令仅供本机 demo；**共享集群或生产前必须轮换**。
3. 勿把 `.env`、真实 Secret、私钥提交进 Git（已在 `.gitignore`）。
4. 对象访问经已鉴权的 `GET /api/v1/tasks/{id}/media`，不要把 bucket 设为公开读。

## Kubernetes（M4 起步）

清单目录：[`k8s/`](../../k8s/)。构建 `annoforge/{api,ml,web}:dev` 后：

```bash
kubectl apply -k k8s/
```

说明见 [`k8s/README.md`](../../k8s/README.md)。**`secret.dev.yaml` 为开发样例，禁止原样用于共享环境。**
