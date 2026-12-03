# task-workflow 规格

## 目的
通过允许状态更新及按 status 过滤列出任务，支撑基本任务生命周期。

## 需求

### 需求：成员可更新任务 status
系统应允许已认证的项目成员将任务 status 更新为支持的取值。

#### 场景：将任务标为 submitted
- **当** 成员将任务 status patch 为 submitted
- **则** 后续 get 显示 status 为 submitted

### 需求：成员可按 status 过滤任务
系统应支持以 status 查询参数列出项目任务。

#### 场景：过滤 ready 任务
- **当** 成员以 status=ready 列出任务
- **则** 仅返回该 status 的任务

### 需求：预标注成功将任务标为 prelabeled
某任务预标注作业成功时，除非任务已处于终态评审 status（`submitted`、`accepted` 或 `rejected`），系统应将该任务 status 设为 `prelabeled`。

#### 场景：ready 任务变为 prelabeled
- **当** status 为 ready 的任务预标注作业成功
- **则** 任务 status 为 prelabeled，且在以 status=prelabeled 列出时出现

### 需求：客户端可过滤并设置 prelabeled status
API 应将 `prelabeled` 接受为 PATCH 与列表过滤的有效任务 status。

#### 场景：按 prelabeled 过滤
- **当** 成员以 status=prelabeled 列出项目任务
- **则** 仅返回该 status 的任务

### 需求：annotator 可在标注页提交任务
Web 标注器应允许能编辑该任务的 annotator 在不离开页面的情况下将任务 status 标为 `submitted`，使用既有任务 status 更新 API。

#### 场景：从标注器工具栏提交
- **当** annotator 在未锁定的可编辑任务上点击 Submit
- **则** 经任务 status API 将任务 status 变为 submitted

### 需求：管理员可接受或拒绝已提交任务
系统应允许项目管理员将任务 status 设为 `accepted` 或 `rejected`。非管理员成员不得通过 status API 设置这些评审 status。

#### 场景：管理员接受已提交任务
- **当** 管理员将任务 status patch 为 accepted
- **则** 任务 status 为 accepted

#### 场景：annotator 不能接受
- **当** annotator 将任务 status patch 为 accepted
- **则** API 返回 forbidden

### 需求：任务 status 变更在项目通道广播
任务 status 成功更新时，系统应在项目实时通道发出 `task.updated` 事件，包含 task id 与新 status。

#### 场景：状态 patch 通知订阅者
- **当** 成员成功 patch 任务 status
- **则** 广播项目范围内的 `task.updated` 事件

### 需求：管理员可将项目成员指派到任务
系统应允许项目管理员通过任务更新设置或清除任务的 assignee 为项目成员。非管理员不得指派。

#### 场景：管理员指派 annotator
- **当** 管理员 PATCH 任务，assignee_id 为项目成员
- **则** 后续任务 GET 包含该 assignee_id 与 assignee_email

#### 场景：非管理员不能指派
- **当** annotator PATCH assignee_id
- **则** API 返回 forbidden

### 需求：可按 assignee 列出任务
系统应允许按 assignee_id 过滤项目任务，包含表示当前用户的 me 别名。

#### 场景：列出项目中指派给我的任务
- **当** 成员以 assignee_id=me 列出项目任务
- **则** 仅返回指派给该用户的任务

### 需求：当前用户可跨项目列出被指派的任务
系统应提供端点，列出当前用户在其可访问项目中被指派的任务。

#### 场景：me tasks 返回指派行
- **当** 已认证用户请求其被指派的任务
- **则** 响应包含 assignee_id 等于该用户的任务

### 需求：成员可读取项目任务进度统计
系统应提供项目范围统计：任务总数、按 status 计数、按 assignee 计数。

#### 场景：统计反映各 status
- **当** 成员在不同 status 下创建任务后请求项目 stats
- **则** by_status 计数与这些任务一致