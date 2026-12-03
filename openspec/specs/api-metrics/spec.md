# api-metrics 规格

## 目的
待定 — 由归档变更 ops-metrics-nfr 创建。归档后更新目的。

## 需求

### 需求：指标端点暴露可抓取的过程与任务 gauge
主 API 应暴露 `GET /metrics`，返回 Prometheus 文本格式；当数据库可达时，包含 up gauge 及按 status 统计的预标注任务数量。

#### 场景：指标包含 up gauge
- **当** 客户端在运行中的 API 上调用 GET /metrics
- **则** 响应为 200，content-type 为文本，且包含 `annoforge_up`

#### 场景：指标包含预标注任务 status gauge
- **当** 存在预标注任务且客户端调用 GET /metrics
- **则** 响应体包含按 status 标注的 `annoforge_prelabel_jobs` 行

### 需求：运维文档提供 API 指标的 Prometheus 抓取路径
项目应文档化并提供起始 Prometheus 配置，用于抓取主 API 的 `/metrics` 端点，可选附带 Grafana。

#### 场景：Prometheus 配置指向 API 指标
- **当** 运维人员检查可观测性 Prometheus 配置
- **则** 其中包含抓取 API 指标路径的 scrape job