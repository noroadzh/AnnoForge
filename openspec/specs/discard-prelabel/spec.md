# discard-prelabel 规格

## 目的

允许标注员丢弃任务上的模型候选标注，而不将其纳入人工草稿集。

## 需求

### 需求：成员可丢弃预标注候选
系统应提供端点，为至少具备 annotator 角色的用户，在可访问任务上移除 `status` 为 candidate 的标注。请求可列出要丢弃的 annotation id；省略时，应丢弃该任务上全部候选。至少移除一条候选时，任务 annotation version 应递增。若无匹配候选，系统应拒绝请求。

#### 场景：丢弃全部候选
- **当** 成员对带有候选标注的任务调用 discard-prelabel，请求体为空
- **则** 移除这些候选标注，且 annotation version 递增

#### 场景：无候选可丢弃
- **当** 成员调用 discard-prelabel 且无匹配候选
- **则** 系统返回校验错误，且不变更 version