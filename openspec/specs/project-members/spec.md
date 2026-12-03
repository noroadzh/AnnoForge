# project-members 规格

## 目的

允许项目管理员以角色管理成员，并对标注工作流强制执行基于角色的写访问。

## 需求

### 需求：管理员可按邮箱添加成员并指定角色
系统应允许项目管理员按邮箱为现有用户添加成员，角色为 admin、annotator 或 viewer。

#### 场景：添加 annotator
- **当** 管理员为可访问项目提交成员邮箱，角色为 annotator
- **则** 该项目下列出该成员关系

### 需求：viewer 不得变更标注
系统应以 forbidden 拒绝 viewer 的标注写尝试。

#### 场景：viewer 更新标注被拒绝
- **当** viewer 对项目内任务执行 PUT 标注
- **则** 系统响应 forbidden