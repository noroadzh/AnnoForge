# realtime-events 规格

## 目的

提供 WebSocket 通道，使客户端可接收项目范围内事件，例如标注更新与预标注完成。

## 需求

### 需求：已认证客户端可订阅项目事件
系统应接受以 JWT 认证的 WebSocket 连接，并允许订阅用户可访问的项目。

#### 场景：使用有效 token 连接
- **当** 客户端以有效的 bearer token 查询参数打开 WebSocket
- **则** 接受该连接

### 需求：预标注失败在项目通道广播
预标注作业失败时，系统应在项目 WebSocket 通道广播 status 为 `failed` 的 `prelabel.done` 事件，使订阅客户端可更新而不仅依赖轮询。

#### 场景：失败作业通知订阅者
- **当** 预标注 worker 将作业标记为 failed
- **则** 广播项目范围内的 `prelabel.done` 事件，status 为 failed

### 需求：作业运行期间广播预标注进度
预标注作业运行期间，系统应在项目通道广播带 job id 与进度百分比的 `prelabel.progress` 事件。

#### 场景：每个任务完成后推送进度
- **当** worker 在多任务作业中完成某一任务的预标注
- **则** 广播带更新进度的 prelabel.progress 事件

### 需求：预标注事件经 Redis 跨进程传递
当 API 与 Celery worker 运行于不同进程时，系统应通过 Redis pub/sub（或等效共享总线）将项目实时事件（含 `prelabel.progress` 与 `prelabel.done`）交付给连接在 API 上的 WebSocket 订阅者。Redis 不可用时，系统可回退为进程内广播，以使本地/eager 模式仍可用。

#### 场景：worker 发布到达 API 订阅者
- **当** Celery worker 发出项目事件且 Redis 可用
- **则** 该项目的 API WebSocket 订阅者收到该事件

#### 场景：无 Redis 时回退
- **当** Redis 发布失败或不可用
- **则** 发射方回退为进程内 hub 广播

### 需求：任务状态更新被广播
任务 status 成功更新时，系统应在项目通道广播带 task id 与 status 的 `task.updated` 事件。

#### 场景：状态 patch 通知订阅者
- **当** 成员成功 patch 任务 status
- **则** 广播项目范围内的 `task.updated` 事件

### 需求：软锁变更在项目实时通道广播
任务软锁被获取或释放时，系统应发出 `task.lock` 项目事件，包含 task id 与 holder 身份字段。

#### 场景：获取锁发出 task.lock
- **当** annotator 获取任务锁
- **则** 订阅者收到该 task_id 的 type 为 task.lock 的事件

### 需求：项目通道广播 presence.update
客户端订阅或离开项目 WebSocket 房间时，系统应广播 `presence.update`，列出该项目当前已连接用户（按 user id 去重），并在可用时包含 user id 与 email。

#### 场景：订阅更新 presence
- **当** 已认证用户成功订阅项目通道
- **则** 订阅者收到含该用户的 `presence.update`

#### 场景：断开更新 presence
- **当** 已订阅客户端断开
- **则** 若该用户无其它连接，订阅者收到不含该用户的 `presence.update`