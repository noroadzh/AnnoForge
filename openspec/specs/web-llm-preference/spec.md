# web-llm-preference 规格

## 目的

允许标注员创建 LLM preference 任务，并将 A/B/tie 选择记录为 preference_pair 标注。

## 需求

### 需求: 用户可创建带 prompt 与 responses 的 llm_preference 任务
Web 应用应允许创建 modality 为 llm_preference 的任务，并将 prompt 与两段 response 文本存入 task meta。

#### 场景: 创建 preference 任务
- **当** 用户创建带 prompt 与两个 responses 的 llm_preference 任务
- **则** 该任务在标注器中可用并带有上述内容

### 需求: 用户可选择更偏好的 response
Web 应用应提供 preference 标注器，记录 chosen 为 a、b 或 tie 的 preference_pair 标注，并通过 annotations API 保存。

#### 场景: 选择 A
- **当** 用户选择 response A 并保存
- **则** 标注集包含 chosen 为 a 的 preference_pair

### 需求: 标注员可对 preference responses 排序
preference 标注器应允许将 response 候选排序为有序列表，并持久化为 `preference_rank` 标注。

#### 场景: 将 A 排在 B 之上
- **当** 用户将 response_a 排在 response_b 之前并保存
- **则** 存储带有该顺序的 preference_rank 项