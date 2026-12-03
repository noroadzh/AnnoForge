# ml-infer 规格

## 目的
提供独立的 ML FastAPI 服务，声明可用模型并返回候选标注 DTO，不拥有业务持久化。

## 需求

### 需求：ML 服务暴露健康检查与模型列表
ML 服务应暴露 health 端点及 models 列表，至少包含 mock adapter。

#### 场景：列出模型包含 mock
- **当** 客户端调用 models 端点
- **则** 响应包含 mock model 条目

### 需求：模型列表报告 stub 或 real 模式
ML models 列表应为支持该能力的 adapter 包含 `mode` 字段，值为 `stub` 或 `real`，以便客户端显示权重是否激活。

#### 场景：列出的模型包含 mode
- **当** 客户端获取 models 列表
- **则** YOLO/SAM/LLM 条目包含 mode 字符串

### 需求：ML infer 返回候选标注 DTO
ML 服务应接受 infer 请求并返回 annotation 形状对象，不向业务数据库写入。

#### 场景：image 的 mock infer
- **当** 客户端使用 mock model 与 image 模态 input 发送 infer 请求
- **则** 响应包含一个或多个 type 为 bbox 的 annotation DTO
- **并且** ML 服务不持久化业务 project 或 task 记录

### 需求：模型列表包含 yolo-detect
ML 服务应在 mock adapter 之外列出 `yolo-detect` model，并可包含表明 YOLO 运行于 real 或 stub 模式的 metadata。

#### 场景：列表包含 yolo
- **当** 客户端调用 models 端点
- **则** 响应包含 `yolo-detect` 条目

### 需求：YOLO infer 使用内嵌 image 字节
ML 服务应接受 `yolo-detect` 的 infer 请求，其 `inputs[].extra.image_b64` 包含 image 字节，解码后返回 bbox 候选 annotation DTO，不向业务数据库写入。

#### 场景：带 image 字节的 stub infer
- **当** 客户端在 stub 模式激活时，使用 model `yolo-detect` 与 image input 的有效 `image_b64` 发送 infer
- **则** 响应包含一个或多个 bbox annotation DTO，其几何依赖解码后的 image 尺寸
- **并且** 这些尺寸不单是 mock adapter 的固定框

#### 场景：缺少 image 字节
- **当** 客户端使用 model `yolo-detect` 发送 infer 且无可用 `image_b64`
- **则** 服务返回明确的 client error（或带明确 error detail 的空 annotations），且不静默编造 mock 风格固定框

### 需求：模型列表包含 sam-segment
ML 服务应列出 `sam-segment` model，并可包含表明 stub 或 real 模式的 metadata。

#### 场景：列表包含 sam
- **当** 客户端调用 models 端点
- **则** 响应包含 `sam-segment` 条目

### 需求：SAM infer 从 image 字节返回 polygon 候选
ML 服务应接受 `sam-segment` 的 infer 请求（含 `inputs[].extra.image_b64`），并返回 `ann_type` 为 polygon、points payload 派生自 image 的候选标注（stub 模式下，几何依赖 image 尺寸）。

#### 场景：stub sam infer
- **当** 客户端在 stub 模式激活时，使用 model `sam-segment` 与有效 `image_b64` 发送 infer
- **则** 响应包含一个或多个至少三点的 polygon annotation DTO
- **并且** 服务不写入业务 DB 记录

#### 场景：sam 缺少 image 字节
- **当** 客户端使用 model `sam-segment` 发送 infer 且无可用 `image_b64`
- **则** 服务返回明确的 client error

### 需求：模型列表包含 llm-preference
ML 服务应列出 `llm-preference` model，并可包含 stub 模式 metadata。

#### 场景：列表包含 llm-preference
- **当** 客户端调用 models 端点
- **则** 响应包含 `llm-preference` 条目

### 需求：LLM preference stub 返回 preference_pair 候选
ML 服务应接受 `llm-preference` 的 infer 请求，返回 `ann_type` 为 preference_pair、payload 含 pairwise preference 字段的候选标注，不向业务数据库写入。

#### 场景：stub llm preference infer
- **当** 客户端使用 model `llm-preference` 发送 infer
- **则** 响应包含一个或多个 preference_pair annotation DTO
- **并且** 服务不写入业务 DB 记录