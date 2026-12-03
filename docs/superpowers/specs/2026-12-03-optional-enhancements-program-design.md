# 设计：可选增强程序（O1–O8）+ O1 Alertmanager

- 日期：2026-12-03
- 状态：O1–O8 **已验证、归档、提交**
- 完成说明：[2026-12-03-optional-enhancements-completion-notes.md](./2026-12-03-optional-enhancements-completion-notes.md)
- 对照：[`srs-gap-priority-backlog.md`](../../../.cursor/plan/srs-gap-priority-backlog.md)

## 1. 总程序

基线与工作室加深已交付。可选增强拆成独立 OpenSpec×`.cursor/plan`，顺序固定：

| # | 切片 | 说明 | ADR |
|---|------|------|-----|
| O1 | Alertmanager | Prometheus 告警路由到本地 AM | — |
| O2 | 全页 E2E smoke | Playwright：登录→项目→标注 | — |
| O3 | 邮件通知 | 指派/质检；SMTP 或 console sink | — |
| O4 | 全局管理后台 | 用户/项目列表 + 禁用用户 | — |
| O5 | 真 LLM | `llm-preference` real | 修订 0008 |
| O6 | 像素掩膜 | brush/mask 或再确认多边形 | 修订 0005 |
| O7 | SSO | OIDC + 本地 JWT | 修订 0006 |
| O8 | OT/CRDT | 共编最小集或砍回 soft lock | 修订 0007 |

后四项开做前必须 **supersede / 修订对应 ADR**。本文件含 O1 详设；O2–O8 开刀时用短 delta 设计或回链本节。

## 2. O1 — Alertmanager（本迭代实现范围）

### 2.1 目标

现有 `AnnoForgeApiDown` / `AnnoForgePrelabelFailed` 经 Prometheus 送到本地 Alertmanager；开发默认可见 firing，receiver 用 webhook→日志或空操作，**不强制真实 SMTP**（邮件属 O3）。

### 2.2 方案

1. 新增 `deploy/observability/alertmanager.yml`：
   - `route.receiver: default`
   - `receivers`：`webhook_configs` 指向可选 `http://am-webhook:8080/`，或仅保留 AM UI 可查的 null/webhook
2. `docker-compose.obs.yml`：
   - `alertmanager` 服务（image `prom/alertmanager`，profile `obs`，端口 `9093`）
   - 挂载 `alertmanager.yml`；可选极简 `am-webhook`（若采用 webhook 打 log）
3. `prometheus.yml`：
   - `alerting.alertmanagers` → `alertmanager:9093`
4. 运维手册：补 AM 入口与查看 Alerts/AM 步骤
5. 单测：obs 配置含 alertmanager；prometheus 含 `alertmanagers`；compose 挂载 AM 配置

### 2.3 非目标

- 生产 HA Alertmanager、PagerDuty、真实邮箱
- 修改现有两条告警表达式语义
- O2–O8 实现

### 2.4 验收

- 配置级：Prometheus 指向 AM；compose profile `obs` 声明 AM
- 文档：手册可指导打开 `:9093`
- `pytest` 配置断言绿

## 3. O2–O8 边界（预告）

| 切片 | 验收要点 | 该刀内不做 |
|------|----------|------------|
| O2 E2E | Playwright smoke 登录→项目→标注页 | 全模态矩阵 |
| O3 邮件 | 指派/质检可发；dev console sink | 营销模板 |
| O4 管理后台 | 超管用户/项目 + 禁用用户 | 计费大屏 |
| O5 真 LLM | 配置后 `mode=real` | 训练平台 |
| O6 掩膜 | brush→mask 导出或维持多边形决议 | 分割训练 |
| O7 SSO | OIDC 旁路 + JWT 并存 | 多 IdP 联邦一期 |
| O8 OT | 最小共编或明确不做 | 光标全同步 |

## 4. 风险

- Compose 只挂 prometheus.yml 时遗漏 AM 挂载 → 与 alerts.yml 同样显式 volume
- Webhook 服务增加运维面 → 优先「仅 AM UI + 静态 webhook 配置」；若无 webhook 容器则用 `webhook_configs` 指向 `http://127.0.0.1:9` 不可达亦可，**推荐**用 AM 内置可空操作的 receiver 文档化「UI 查 firing」
