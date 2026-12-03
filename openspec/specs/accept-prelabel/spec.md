# accept-prelabel 规格

## 目的
允许标注员接受模型候选标注，使其成为可编辑的人工标注。

## 需求

### 需求：成员可接受候选标注
系统应提供在任务上接受候选标注的端点，相应地变更其 source/status，并递增 annotation_version。

#### 场景：接受全部候选
- **当** 成员对有候选标注的任务调用 accept-prelabel
- **则** 这些候选不再处于 candidate 状态
- **并且** annotation_version 递增