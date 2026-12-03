# 设计：task-assign-qc-flow（Wave 1）

已确认方案 A：轻量 `assignee` + 独立质检页 +「我的任务」。

## 范围

- 将库表已有字段 `tasks.assignee_id` 贯通 API / UI。
- 管理员为项目成员分派；标注员看 `/my-tasks`；管理员在 `/projects/:id/review` 质检。
- 复用既有 Accept / Reject 状态流转。

## 非目标

SSO、组织租户、邮件通知、OT、修订视觉 diff、Wave 2–3 页面。

## API

- `TaskOut`：`assignee_id`、`assignee_email`（关联查询）。
- `PATCH /tasks/{id}` 请求体扩展可选 `assignee_id`（管理员）；状态规则不变。
- `GET /projects/{id}/tasks?status=&assignee_id=`（管理员/成员）；`assignee_id=me` 解析为当前用户。
- `GET /me/tasks?status=` — 当前用户在可访问项目中被分派的任务。

## Web

- 导航：Projects | My tasks。
- 项目详情：分派人列 + 管理员 Select 分派；链到 Review。
- `/my-tasks`：表格 → 打开标注器。
- `/projects/:id/review`：默认已提交列表 → 打开任务 / Accept / Reject。

## 角色

- 分派：admin。
- 标注已分派任务并提交：annotator+。
- 质检通过/驳回：admin（既有能力）。
