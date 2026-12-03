# audit-log 规格

## 目的

记录敏感项目操作（如标注导出、项目归档），供后续问责使用。

## 需求

### 需求：系统记录导出与归档审计事件
成员成功导出项目标注（JSON 或 COCO），或管理员归档项目时，系统应追加审计事件。每条事件应包含 actor、project、action 名称及可选 metadata。本能力内应用 API 不得更新或删除审计事件。

#### 场景：JSON 导出创建审计事件
- **当** 成员成功为某项目导出 annotations JSON
- **则** 为该 actor 与 project 存储 action 为 export.annotations 的审计事件

#### 场景：COCO 导出创建审计事件
- **当** 成员成功为某项目导出 COCO JSON
- **则** 为该 actor 与 project 存储 action 为 export.coco 的审计事件

#### 场景：归档创建审计事件
- **当** 管理员归档某项目
- **则** 为该 actor 与 project 存储 action 为 project.archive 的审计事件

### 需求：管理员可列出项目审计事件
系统应允许项目管理员列出该项目的审计事件，按时间从新到旧，包含 action、actor 身份、时间戳及可选 metadata。非管理员不得获得列表。

#### 场景：导出后管理员列出事件
- **当** 管理员请求已有导出审计记录的项目审计事件
- **则** 响应包含这些事件，按 newest 到 oldest 排序

#### 场景：非管理员被禁止
- **当** 非管理员成员请求某项目的审计事件
- **则** API 返回 forbidden

### 需求：系统记录项目删除审计事件
管理员永久删除项目时，系统应追加 action 为 `project.delete` 的审计事件，metadata 中包含 actor 与 project 身份。

#### 场景：删除创建审计事件
- **当** 管理员删除某项目
- **则** 为该 actor 存储 action 为 project.delete 的审计事件