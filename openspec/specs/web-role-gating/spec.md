# web-role-gating 规格

## 目的

在 Web UI 中强制执行项目成员 role，使 viewer 保持只读，仅 admin 可见项目管理控件。

## 需求

### 需求: Web UI 解析当前用户的项目 role
Web 应用应根据成员数据确定已登录用户在当前打开项目中的 role。

#### 场景: 已知成员 role
- **当** 已登录用户打开其所属的项目
- **则** UI 知晓其在该项目中是 viewer、annotator 还是 admin

### 需求: viewer 不得在 UI 中执行写操作
Web 应用应对 viewer 禁用或隐藏标注保存、会变更的绘图工具、任务创建/上传、status 编辑与 prelabel 触发。

#### 场景: viewer 打开标注器
- **当** viewer 打开任务标注器
- **则** 保存、prelabel、accept/discard 及会变更的工具不可用

### 需求: 仅 admin 可见项目管理写操作
Web 应用应将成员管理、label schema 编辑与 archive 操作限制为 admin（annotator 可标注但不可管理）。

#### 场景: annotator 打开 settings
- **当** annotator 打开项目 settings
- **则** 成员添加/role/移除、label 保存与 archive 控件被禁用或隐藏，而 export 下载仍可用