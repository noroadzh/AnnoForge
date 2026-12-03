# prelabel-jobs 规格

## 目的
允许项目成员入队异步预标注任务，调用 ML 服务并为人工审阅持久化候选标注。

## 需求

### 需求：用户可为项目任务创建预标注 job
系统应允许已认证项目成员创建 prelabel job，指定 model name 与 task id 列表，并入队异步执行。

#### 场景：创建 job
- **当** 成员为可访问项目 POST 有效的 model 与 task id
- **则** 系统返回 status 为 queued 或 running 的 job id
- **并且** 调度后台执行

### 需求：用户可查询 job 进度
系统应为可访问的 job 暴露 job status 与 progress。

#### 场景：获取 job
- **当** 成员按 id 获取其可访问的 job
- **则** 响应包含 status 与 progress 字段

### 需求：成功的 job 写入候选标注
ML 推理成功时，系统应在目标任务上写入 source 为 model、status 为 candidate 的标注。

#### 场景：mock ML 下 job 成功
- **当** job 针对 mock ML adapter 成功运行
- **则** 受影响任务获得 candidate 标注
- **并且** job status 变为 succeeded

### 需求：Worker 为 ML infer 嵌入媒体字节
对 image（或其他依赖媒体的）模态执行 prelabel job 时，系统应通过 media service 加载各 task 的 media，并在 ML infer 请求 `inputs[].extra.image_b64` 中包含 base64 编码字节，受配置的最大尺寸限制。

#### 场景：infer payload 包含 image_b64
- **当** job 为在尺寸限制内可读 media 的任务运行
- **则** 该任务的 ML infer 请求包含非空 `extra.image_b64`

#### 场景：媒体读取或尺寸失败使 job 失败
- **当** job 中某 task 的 media 无法读取或超过尺寸限制
- **则** job status 变为 failed
- **并且** job error 描述失败原因

### 需求：预标注支持无需 image 字节的 text 与 preference 任务
prelabel job 针对 text 或 llm_preference 任务时，系统应使用 task meta 中模态相应的 extras 调用 ML infer API，且不要求 image media 字节。

#### 场景：text 任务上以 llm-preference 预标注
- **当** prelabel job 在带 meta text 的 text 任务上运行 llm-preference
- **则** job 可成功并写入 preference_pair 候选，且无需加载 image media

### 需求：API 代理 ML models 列表
系统应暴露已认证端点，代理 ML 服务 models 列表，使 web 客户端不直接调用 ML 服务。

#### 场景：代理 models
- **当** 已认证用户请求 API ml models 端点且 ML 可达
- **则** 响应包含 ML 服务返回的 models

### 需求：视频预标注将 poster 帧作为 image input 发送
为 video 任务构建 ML infer input 时，系统应提取静止帧，以 modality image 提供为 `image_b64`，供视觉 adapter 使用。

#### 场景：JPEG 字节标为 video 仍透传
- **当** video media 字节为 JPEG
- **则** infer input modality 为 image，且 image_b64 解码为这些字节

#### 场景：audio 模态不发送为 image_b64
- **当** modality 为 audio
- **则** build_infer_input 抛出明确的 ValueError

### 需求：视频预标可按 params.times 抽帧
当为 video 任务运行 prelabel job 时，系统应接受可选 `params.times`（秒列表）。对每个时刻应提取接近该时刻的帧用于视觉推理。当 `times` 缺省或为空时，应保持 poster/首帧行为。

#### 场景：按给定时刻 seek 抽帧
- **当** video 任务 prelabel 的 `params.times` 含正数时刻 T
- **则** infer input 由接近 T 的帧构建（而非仅 t=0）

#### 场景：无 times 时默认 poster
- **当** video 任务 prelabel 未提供 `params.times`
- **则** 仍按 poster/首帧提取

### 需求：视频预标候选携带 payload.t
对 video 任务，由定时帧产生的几何候选应包含 `payload.t`（秒），以便客户端按播放时间过滤。

#### 场景：几何候选 stamp t
- **当** video 任务在时刻 T 完成视觉预标
- **则** 持久化几何候选 payload 含与 T 一致的 `t`

### 需求：视频预标支持均匀时间采样
当缺少 `params.times` 时，系统应接受 `params.interval_sec`（及可选 `t_start`/`t_end`/`max_frames`）生成采样时刻列表，抽帧推理并为几何候选 stamp `payload.t`。显式 `params.times` 优先于采样。

#### 场景：按间隔采样
- **当** video prelabel 提供 `interval_sec` 与 `max_frames` 且无 `times`
- **则** 系统最多对 `max_frames` 帧按间隔推理

#### 场景：显式 times 优先
- **当** 同时提供 `times` 与 `interval_sec`
- **则** 使用 `times`，不按 interval 展开