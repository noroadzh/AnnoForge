# task-annotation 规格

## 目的
在项目下管理标注任务，并以乐观并发持久化标注文档，支撑标注工作流。

## 需求

### 需求：用户可在可访问项目中创建并列出任务
系统应允许在可访问项目下创建任务（含 modality 与可选 media_key），并列出这些任务。

#### 场景：创建任务
- **当** 项目成员以 modality 与可选 media_key 创建任务
- **则** 系统返回该任务，包含 id 与 status

#### 场景：列出任务
- **当** 项目成员列出该项目的任务
- **则** 响应包含属于该项目的任务

### 需求：用户可读写标注并校验版本
系统应允许读取任务的标注，并在所提供 version 与任务 annotation_version 一致时整体替换标注，随后递增 version。

#### 场景：保存标注成功
- **当** 成员以当前 version 提交标注
- **则** 系统存储标注并返回新 version

#### 场景：版本冲突
- **当** 成员以过期 version 提交标注
- **则** 系统响应 conflict 错误且不应用该写操作

### 需求：未认证访问任务 API 被拒绝
任务与标注端点应要求认证。

#### 场景：未认证创建任务
- **当** 客户端在无有效 token 时创建任务
- **则** 系统响应 unauthorized

### 需求：系统记录标注修订快照
标注替换成功后，系统应为该任务存储带新 version 与 items 快照的 revision 行。

#### 场景：PUT 创建 revision
- **当** annotator 以匹配的 version PUT 标注
- **则** GET annotation-revisions 包含新 version 的条目

### 需求：成员可列出近期标注修订
系统应允许项目成员列出任务的近期修订，按从新到旧排序。

#### 场景：成员列出 revisions
- **当** 成员请求其可访问任务的 annotation revisions
- **则** 响应为自新到旧排序的列表

### 需求：annotator 可恢复先前标注修订
系统应允许 annotator 在所提供 version 与当前 annotation_version 一致时，将已存储 revision 的 items 恢复到任务上，并产生新的 revision 快照。

#### 场景：恢复先前 revision
- **当** annotator 以当前 version 恢复某一 revision
- **则** 任务标注与该 revision 的 items 一致且 version 递增