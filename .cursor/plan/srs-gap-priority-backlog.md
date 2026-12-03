# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（基线文档收尾：README / SRS / ADR / 概要设计 §13）

## 跳过 / 延后

| ID | 说明 | ADR |
|----|------|-----|
| F-COL-02 OT | soft lock only | [0007](../../docs/adr/0007-task-soft-lock.md) |
| F-IMG-02 像素掩膜 | 多边形近似 | [0005](../../docs/adr/0005-segmentation-polygon-approx.md) |
| F-ML-04 真 LLM | stub + JSON preferences 导出 | [0008](../../docs/adr/0008-llm-preference-stub-export.md) |
| SSO | 本地 JWT 账号；企业 SSO 另开 | [0006](../../docs/adr/0006-jwt-local-auth.md) |

## 产品化分期

| Wave | 状态 | 内容 |
|------|------|------|
| 1 派工+质检 | **DONE** | assignee、`/my-tasks`、`/review` |
| 2 账号 | **DONE** | `/account` 改资料/改密 |
| 3 看板 | **DONE** | `/dashboard` + `/stats` |
| 文档基线收尾 | **DONE** | README 对齐；SRS §9 / 概要 §13 关闭 |

## 仍可选

SSO、邮件通知、全页 E2E 耗时、真 LLM / 多帧预标、全局管理后台、运维手册与字段级 OpenAPI 归档。

## 本轮完成

| 项 | 状态 |
|----|------|
| 修订可视化 diff（叠画） | **DONE**（已归档 `openspec/changes/archive/2026-12-03-annotation-revision-visual-diff/`） |
