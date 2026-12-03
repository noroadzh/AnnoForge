# web-label-schema-ui 规格

## 目的

允许项目管理员从 Web UI 查看并保存项目 label schema 定义。

## 需求

### 需求: 用户可查看并保存 label schema labels
Web 应用应加载项目 label schema，并应允许通过 label-schema API 保存包含带 id 与 name 字段的 labels 列表的更新定义。

#### 场景: 保存 labels
- **当** 管理员在项目 settings 的 labels 标签页保存 labels 列表
- **则** 后续加载显示已保存的 labels