# 基线文档收尾

> 纯文案 / ADR；跳过 OpenSpec。依据已实现行为与 backlog 延后项。

## 目标

对齐 README 与真实能力；关闭 SRS §9 与概要设计 §13；补 ADR。

## 已确认决策（写入 ADR / SRS）

| 议题 | 决策 |
|------|------|
| 登录 | 本地账号 + JWT；企业 SSO 延后 |
| 分割 | 多边形近似（既有 ADR 0005） |
| 协作冲突 | soft lock + TTL；不做 OT |
| LLM 偏好导出 | AnnoForge JSON preferences；ML 适配器 stub |
| Annotation schema | `ann_type` + 模态 payload；见详细设计 |

## 步骤

1. [x] ADR 0006 JWT 本地账号、0007 soft lock、0008 LLM stub/偏好导出
2. [x] 更新根 README 开发状态
3. [x] SRS：状态、M3/M4、§9 → 已决议
4. [x] 概要设计 §13 勾选并链 ADR
5. [x] backlog + 文档清单索引
