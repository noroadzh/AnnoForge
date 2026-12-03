# LLM 偏好：stub 适配器 + JSON 导出

- 状态：Accepted（real 模式见 [0010](./0010-llm-preference-real.md)）
- 日期：2026-12-03

## 背景

SRS 开放问题：LLM 偏好数据模型与导出对齐哪家评测规范。`server/ml` 的 `llm-preference` 无真实推理权重路径。

## 决策

1. **预标注**：`llm-preference` 适配器保持 **stub**（产出 `preference_pair` 候选）；真 LLM 另开变更。  
2. **人工标注 / 存储**：`ann_type` 偏好相关 payload（成对选择 / 排序）存 PostgreSQL JSON。  
3. **导出**：优先 **AnnoForge JSON preferences**（项目导出 API），不强制对齐单一外部排行榜格式；若需 HF / Arena 等格式再增量适配。

## 后果

- 利：不阻塞偏好 UI 与导出闭环  
- 弊：无真实模型打分；跨基准格式需后续映射  
