# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-03（功能需求收口：均匀采样 + 成员审计）

## 跳过 / 延后（ADR，非本基线必做）

| ID | 说明 | ADR |
|----|------|-----|
| F-COL-02 OT | soft lock only | [0007](../../docs/adr/0007-task-soft-lock.md) |
| F-IMG-02 像素掩膜 | 多边形近似 | [0005](../../docs/adr/0005-segmentation-polygon-approx.md) |
| F-ML-04 真 LLM | stub | [0008](../../docs/adr/0008-llm-preference-stub-export.md) |
| SSO | 本地 JWT | [0006](../../docs/adr/0006-jwt-local-auth.md) |

## SRS §4 功能需求状态

| 区块 | 状态 |
|------|------|
| F-AUTH / F-PRJ / F-IMG / F-ML / F-COL-01 / F-UX | **基线 DONE**（含审计加宽、成员审计、视频当前帧+均匀采样、presence） |
| F-VID / F-TXT / F-AUD / F-LLM UI | **MVP DONE**（真 LLM / 工作室级音视频体验仍可选） |
| F-COL-02 | **PARTIAL→决议**：soft lock DONE；OT 延后 |

## 本轮新增归档

| 项 | 归档 |
|----|------|
| 视频均匀采样预标 | `2026-12-03-video-prelabel-uniform-sample` |
| 成员变更审计 | `2026-12-03-audit-member-ops` |

## 仍非功能 / 企业增强（非 §4 硬缺口）

邮件通知、全局管理后台、真 LLM、SSO、OT、像素掩膜、M4 运维手册/告警、全页 E2E、OpenAPI 归档。
