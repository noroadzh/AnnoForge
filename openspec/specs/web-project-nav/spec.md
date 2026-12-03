# web-project-nav 规格

## 目的

允许已认证用户通过 Web 外壳浏览并创建项目与任务，以便在标注画布存在之前即可在工作区中导航。

## 需求

### 需求: 已认证用户可列出并创建项目
Web 应用应列出当前用户可访问的项目，并应通过主 API 允许使用 name 与可选 description 创建项目。

#### 场景: 创建后在列表中可见
- **当** 已认证用户使用 name 创建项目
- **则** 新项目出现在项目列表中

### 需求: 已认证用户可打开项目并管理任务
Web 应用应显示带任务列表的项目详情，并应允许使用 modality 与 media_key 创建任务（本能力不含 media upload UI）。

#### 场景: 在项目上创建任务
- **当** 已认证用户打开项目并使用 modality 与 media_key 创建任务
- **则** 该任务出现在该项目的任务列表中

### 需求: 禁止或缺失的项目应清晰呈现
Web 应用应在 API 拒绝或找不到项目时显示错误状态，而不留下空白损坏页面。

#### 场景: 不可访问的项目
- **当** 已认证用户打开其无法访问的 project id
- **则** 应用显示明确错误，且不假装项目已加载

### 需求: 用户可按 status 筛选项目任务
Web 应用应允许按受支持的 task status 筛选项目任务列表，使用对应的 status 查询参数请求列表 API，并应支持在不带 status 筛选的情况下列出全部任务。

#### 场景: 筛选 ready
- **当** 用户在项目任务列表选择 status ready
- **则** 应用请求 status=ready 的任务
- **并且** 表格仅显示返回的任务

### 需求: 用户可从项目列表更新任务 status
Web 应用应允许通过 task patch API 从项目任务列表更改任务的 status，并应在列表中反映更新后的 status。

#### 场景: 标记为 submitted
- **当** 用户在项目列表将某任务的 status 设为 submitted
- **则** 应用以该 status patch 该任务
- **并且** 列表中该任务显示为 submitted

### 需求: 管理员可从 settings 归档项目
Web 应用应为项目 admin 用户在项目 settings 页提供 archive 操作。归档成功后，应用应导航回项目列表。

#### 场景: 从 settings 归档
- **当** 项目 admin 在项目 settings 确认 archive
- **则** 应用调用 project update API，status 为 archived，并返回项目列表

### 需求: 标注员可打开 My Tasks 与项目 Review 界面
Web 应用应暴露 My Tasks 页面展示分配的工作，以及项目 Review 页面展示待 QC 的 submitted 任务。

#### 场景: 导航至 my tasks
- **当** 已登录用户从导航打开 My Tasks
- **则** 其看到分配给自己的任务及进入标注器的链接

#### 场景: 管理员打开 review 队列
- **当** admin 打开项目的 Review 页面
- **则** 其看到该项目的 submitted 任务及 accept/reject 操作

### 需求: 项目 dashboard 页面显示进度统计
Web 应用应暴露项目 dashboard 页面，加载并显示项目 stats。

#### 场景: 从项目打开 dashboard
- **当** 用户打开项目 dashboard 路由
- **则** 显示该项目的 status 汇总数据