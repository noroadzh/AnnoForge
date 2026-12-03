# 文档中文化

> 纯文案：跳过 OpenSpec；本 plan 为执行清单。

## 目标

将仓库中面向人读的英文说明改为中文；技术标识（路径、API、命令、字段名）保留原文。

## 范围与策略

| 优先级 | 范围 | 策略 |
|--------|------|------|
| P1 | `web/README.md`、`k8s/README.md`、`docs/superpowers/specs/*` | 全文中文化 |
| P2 | `.cursor/plan/*.md`（英文 Implementation Plan） | 标题/步骤/说明改中文；代码块与路径保留 |
| P3 | `openspec/specs/**` | **暂缓**：保留英文 SHALL 规范句；若需可读性可后续加「中文摘要」节 |
| 跳过 | 已中文的 `docs/**`、根 `README.md`、`AGENTS.md`、`server/**/README.md` | 不动 |

## 步骤

1. [x] 中文化 P1 四份人读文档
2. [x] 批量中文化 `.cursor/plan/` 英文 plan（保留勾选状态与 OpenSpec 链接）
3. [x] 抽查：命令可复制、链接有效、无整段残留纯英文说明
4. [x] `openspec/specs` 中文化 Purpose / Requirement / Scenario 描述；保留路径与标识符
5. [ ] （可选）`openspec/changes/archive/**` 历史变更提案 — 默认不改，除非需要检索一致性

## 验收

- P1 打开即为中文说明 + 英文标识混排
- plan 文件可读，勾选与路径未被破坏
