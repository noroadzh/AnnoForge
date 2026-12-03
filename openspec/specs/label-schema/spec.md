# label-schema 规格

## 目的
允许项目成员读取并更新版本化的标签 schema，定义项目中可用于标注的标签。

## 需求

### 需求：项目成员可 get 与 put 标签 schema
系统应允许已认证项目成员检索并替换项目的 label schema 定义 JSON；put 时递增 schema version。

#### 场景：put 后 get schema
- **当** 成员为可访问项目 put label schema 定义
- **则** 后续 get 返回该定义，且 version 至少为 1

### 需求：项目标签 schema 可列出允许的标注类型
项目 label schema 定义可包含 `annotation_types` 作为模态或工具标识符列表。管理员应能在项目设置中编辑该列表。非空时，创建任务 UI 应将模态选择限制在该列表内。

#### 场景：管理员保存 annotation types
- **当** 管理员在 label schema 上保存 annotation_types
- **则** 后续 get 在 definition_json 中返回这些 types