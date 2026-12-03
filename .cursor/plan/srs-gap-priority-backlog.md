# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（PARTIAL 收口序 1–3 已落地）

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
| 1–3 + 文档基线 | **DONE** | 派工/账号/看板 + SRS 开放项关闭 |

## 推荐收口序（用户：一律按推荐、勿再选）

1. ~~视频当前帧预标~~ **DONE** → `archive/2026-12-03-video-prelabel-current-frame`
2. ~~WS 在线/占用提示~~ **DONE** → `archive/2026-12-03-ws-project-presence`
3. ~~审计面加宽~~ **DONE** → `archive/2026-12-03-audit-sensitive-ops-widen`

## 仍可选（未动）

均匀采样多帧预标、SSO、邮件、真 LLM、全局管理后台、M4 运维手册/告警、全页 E2E、OpenAPI 归档。
