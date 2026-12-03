# web-prelabel-ui 规格

## 目的

允许标注员为当前任务启动 prelabel job、观察完成状态、在画布上审查模型候选，并通过现有 API 将其采纳为人工标注。

## 需求

### 需求: 用户可为当前任务启动 prelabel job
Web 应用应允许 annotator 页面上的已认证用户创建针对当前任务的 prelabel job，模型从可用 models 列表中由**用户选择**（当 models API 不可用时回退到 `mock-detect`、`yolo-detect` 等已知默认值）。

#### 场景: 使用所选模型启动 job
- **当** 用户选择模型并在已打开的任务上启动 prelabel
- **则** 应用使用该 model id 创建 prelabel job 并显示其状态

### 需求: 用户可在 job 完成后刷新并看到候选
Web 应用应在当前任务的 prelabel job 成功完成时刷新任务标注，并应在画布上将 model candidate 标注与人工标注在视觉上区分。

#### 场景: 成功后出现候选
- **当** 已打开任务的 prelabel job 达到 succeeded 状态
- **则** 画布以与人工框不同的方式反映新加载的 candidate 标注

### 需求: 用户可采纳 prelabel 候选
Web 应用应提供操作，为当前任务调用 accept-prelabel API，然后重新加载标注，使已采纳项不再仅作为候选处理。

#### 场景: 采纳后更新标注
- **当** 用户在带有候选的任务上采纳 prelabel
- **则** 应用调用 accept-prelabel 并刷新标注集

### 需求: 用户可丢弃 prelabel 候选
Web 应用应提供操作，为当前任务调用 discard-prelabel API，然后重新加载标注，使已丢弃的候选不再出现。

#### 场景: 丢弃后更新标注
- **当** 用户在带有候选的任务上触发 discard candidates
- **则** 应用调用 discard-prelabel 并刷新标注集

### 需求: 用户可重试失败的 prelabel job
Web 应用应在 prelabel job 失败时显示 job 错误，并应提供调用现有 retry API 的重试操作。

#### 场景: 失败后重试
- **当** 已打开任务的 prelabel job 达到 failed 状态
- **则** 应用显示错误并允许用户重试该 job

### 需求: 回退 models 包含 sam-segment
当 ML models API 不可用时，Web 应用应在回退 prelabel model 选项中包含 `sam-segment`，与 mock 与 yolo 条目并列。

#### 场景: 回退列表包含 sam
- **当** models API 失败且标注器加载回退 models
- **则** `sam-segment` 可供选择

### 需求: 回退 models 包含 llm-preference
当 ML models API 不可用时，Web 应用应在回退 prelabel model 选项中包含 `llm-preference`。

#### 场景: 回退列表包含 llm-preference
- **当** models API 失败且标注器加载回退 models
- **则** `llm-preference` 可供选择

### 需求: 非几何 prelabel 候选保留在标注集中
Web 应用应将非几何 candidate 标注（如 preference_pair）保留在已加载标注集中，以便 accept/discard 操作可作用于它们，即使画布不绘制这些类型。

#### 场景: preference 候选计入
- **当** 标注包含 preference_pair 候选
- **则** 标注器将其视为 accept/discard 控件的候选

### 需求: 用户可为多个所选任务启动 prelabel
Web 应用应允许 annotator 或 admin 在项目详情页选择一个或多个任务，并使用这些 task ids 启动单个 prelabel job。

#### 场景: 从项目详情批量 prelabel
- **当** 用户选择多个任务并使用所选模型运行 prelabel
- **则** 使用那些 task_ids 调用 API 并创建 job

### 需求: 视频标注器将当前播放时刻传入 prelabel
在视频标注页，用户为当前任务启动 prelabel 时，客户端应在请求中包含 `params.times`，值为当前播放器时间（秒）。

#### 场景: 在 scrub 位置运行 prelabel
- **当** 用户在播放器位于时刻 T 时对视频任务运行 prelabel
- **则** 创建 prelabel 请求的 `params.times` 包含 T

#### 场景: 图像 prelabel 不变
- **当** 用户对图像任务运行 prelabel
- **则** 客户端无需发送视频 `times`

### 需求: 视频标注器可启动采样 prelabel
视频标注器应提供与「当前帧」不同的均匀采样 prelabel 入口（间隔与最大帧数）。

#### 场景: Sample prelabel 发送间隔参数
- **当** 用户在视频任务上启动 sample prelabel
- **则** 创建 job 请求包含 `interval_sec` 与 `max_frames`