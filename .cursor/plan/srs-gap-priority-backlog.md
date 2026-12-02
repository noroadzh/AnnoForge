# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-02（诚实复审 + 本轮收口）

## 跳过 / 延后（明确不做）

| ID | 说明 |
|----|------|
| F-COL-02 OT | 仅 soft lock + 乐观版本；**不做 OT** |
| F-IMG-02 像素掩膜 | 已用多边形近似（ADR 0005） |
| F-ML-04 真 LLM 权重 | stub 契约保留；真权重延后（YOLO/SAM 可用 env 开 real） |

## 本轮已关闭 / 收窄

| ID | 状态 | 说明 |
|----|------|------|
| F-PRJ-03 | DONE | Admin Accept/Reject + 批量 |
| F-COL-01 | DONE | `task.updated` WS |
| F-ML-04 | PARTIAL→可运维 | stub/real `mode` UI + Compose/README 开权重说明（真 LLM 仍延后） |
| F-PRJ-04 | DONE（阶段） | JSON/COCO/YOLO-JSON + **YOLO zip**（`.txt` 包） |
| F-VID-01 | DONE（阶段） | 时间轴几何 + **`video_span` 区间** |
| F-PRJ-01 | DONE（阶段） | 标签 + **`annotation_types` 项目配置** |

## 仍可选 / 未做

| Pri | ID | 缺口 |
|-----|-----|------|
| P1 | F-AUTH-03 | 无硬删项目（仅归档审计） |
| P1 | F-LLM-01 | 无 ranking/排序 UI |
| P1 | F-PRJ-04 | 无 VOC 等更多格式 |
| — | NFR-01/03/06 | 性能基准、扩缩验证、指标栈 |

## 工作流文档

人读约定：[`docs/03-交付实施/开发工作流-OpenSpec-Superpowers.md`](../../docs/03-交付实施/开发工作流-OpenSpec-Superpowers.md)  
硬门禁：`.cursor/rules/workflow-openspec-superpowers.mdc` + `AGENTS.md`
