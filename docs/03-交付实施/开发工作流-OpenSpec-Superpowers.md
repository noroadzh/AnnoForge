# 开发工作流：OpenSpec × Superpowers × Cursor Plan

| 项 | 内容 |
|----|------|
| 状态 | 生效 |
| 权威规则 | [`.cursor/rules/workflow-openspec-superpowers.mdc`](../../.cursor/rules/workflow-openspec-superpowers.mdc)、[`AGENTS.md`](../../AGENTS.md) |

本文是给人读的约定说明；Agent 以 Cursor rules / AGENTS 为硬门禁。

## 1. 为何三件套

| 产物 | 回答的问题 | 落点 |
|------|------------|------|
| **Superpowers brainstorming / OpenSpec explore** | 做什么、不做啥、默认方案 | 对话（需确认后再往下，除非用户明确「免逐步确认 / 继续按 backlog」） |
| **OpenSpec change** | 为何改、验收场景、设计决策 | `openspec/changes/<name>/`（proposal / design / specs / tasks） |
| **Cursor Plan** | 改哪些文件、怎么 TDD、怎么勾选推进 | `.cursor/plan/<name>.md`（文首必须链回 OpenSpec） |

**禁止**：只有 OpenSpec 就写 `web/`/`server/`；只有口头 TODO 或只有 IDE 内部 plan、仓库无 `.cursor/plan/`。

本仓库 **不以** Superpowers 默认的 `docs/superpowers/plans/` 作为可版本管理的执行计划正文；以 **`.cursor/plan/`** 为准。

## 2. 主链路（前端与后端均强制）

```text
brainstorming / explore
  → openspec propose（proposal + design + specs + tasks）
  → writing-plans（.cursor/plan/<name>.md）
  → openspec apply + TDD（改 web/ 与 server/）
  → openspec archive（+ sync specs）
```

口令：`探索` → explore/brainstorm；`提案` → propose；`写计划` → writing-plans；`实现` → apply；`归档` → archive。

### 硬门禁

1. 未澄清并确认方案前：禁止写业务代码、禁止 scaffold。  
2. 未完成 OpenSpec propose 四件套前：禁止写 `.cursor/plan` 之外的实现。  
3. 未写入够格 `.cursor/plan/<name>.md` 前：禁止改 `web/` 或 `server/`。  
4. 实现必须按 plan 勾选；完成后 archive 并同步 `openspec/specs/`。

### 可跳过 OpenSpec

仅限：**单文件**且无接口 / 行为 / 模型变更的纯文案或注释小修（仍建议极短 plan）。

## 3. Superpowers 技能怎么用

| 阶段 | 技能（概念） | 本仓库注意 |
|------|--------------|------------|
| 澄清 | brainstorming / openspec-explore | 多子系统先拆片；默认方案写入 proposal |
| 提案 | openspec-propose | 只产规划产物；实现另开 apply（用户若口令「实现/继续」且已有 backlog 确认，可同会话连续 apply） |
| 计划 | writing-plans | 计划正文写入 `.cursor/plan/`，不要只写在 chat |
| 实现 | openspec-apply / TDD / subagent-driven | 按 tasks 勾选；前后端可委派 `.cursor/agents/` |
| 收尾 | openspec-archive / verification | archive 前勾选属实；必要时 `/verifier` |

## 4. OpenSpec CLI（仓库根）

```bash
openspec list
openspec new change "<kebab-name>"
openspec status --change "<name>"
openspec archive "<name>" --yes
```

Change 目录应含：`proposal.md`、`design.md`、`tasks.md`、`specs/<capability>/spec.md`。

## 5. Cursor Plan 模板要求

`.cursor/plan/<name>.md` 至少包含：

- 文首 `OpenSpec:` 链到 `openspec/changes/<name>/`
- Goal / 涉及文件路径
- 分步 TDD（失败测试 → 实现 → 命令）
- 勾选框与 OpenSpec `tasks.md` 对齐

## 6. 与 SRS backlog 的关系

缺口追踪见 [`.cursor/plan/srs-gap-priority-backlog.md`](../../.cursor/plan/srs-gap-priority-backlog.md)。

- **切片「完成」≠ SRS 全文验收**：backlog 须区分 DONE / PARTIAL / DEFERRED。  
- 用户说「继续」且已确认自主关缺口时：按 backlog 建议序连续走完整链路，**不必逐步再确认**；若改默认方案（如真做 OT / 像素掩膜）仍须先澄清。

## 7. 相关入口

- 架构目录：`.cursor/rules/architecture.mdc`
- 子 Agent：`.cursor/agents/`
- 规格主库：`openspec/specs/`
