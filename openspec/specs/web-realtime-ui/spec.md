# web-realtime-ui 规格

## 目的

将浏览器连接至项目 WebSocket 通道，使用户在不依赖完整协作的情况下接收 prelabel 完成与标注更新的轻量通知。

## 需求

### 需求: 客户端可使用 JWT 订阅项目事件
Web 应用应使用会话 access token 向 API 打开 WebSocket，并在用户处于需要事件的项目范围内视图时订阅当前 project id。

#### 场景: 订阅成功
- **当** 已认证用户进入启用 realtime 的项目标注器或项目视图
- **则** 客户端在连接后发送针对该项目的 subscribe 操作

### 需求: 客户端呈现 prelabel 与 annotation 事件
Web 应用应对 `prelabel.done` 与 `annotation.updated` 事件显示非阻塞通知，并在事件涉及当前打开的任务时重新加载标注。

#### 场景: 已打开任务的 prelabel 完成
- **当** 在用户打开该项目时收到 `prelabel.done` 事件
- **则** 用户看到通知，且在适用时打开任务的标注器刷新标注

### 需求: 项目详情根据项目事件刷新任务
项目详情页应订阅项目 WebSocket，并在 prelabel 完成或标注更新时刷新任务列表。

#### 场景: prelabel 完成后刷新列表
- **当** 在查看项目详情时收到 prelabel.done 事件
- **则** 重新加载任务列表

### 需求: 标注器响应 task.lock 事件
标注器页面应在收到针对打开任务的 `task.lock` 事件时更新 lock-blocked 状态，并在锁释放时尝试 acquire。

#### 场景: 锁释放后清除阻塞并重试
- **当** 打开的任务收到 locked_by 为 null 的 task.lock
- **则** 客户端再次尝试 acquire 锁

### 需求: UI 展示项目在线 presence
已订阅项目 WebSocket 的项目相关页面应展示来自 `presence.update` 的当前在线用户 email。

#### 场景: 标注器展示在线列表
- **当** 标注器收到当前项目的 `presence.update`
- **则** UI 展示所列用户 email（或空在线提示）