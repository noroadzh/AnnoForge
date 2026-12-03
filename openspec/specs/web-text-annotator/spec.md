# web-text-annotator 规格

## 目的

允许标注员在不使用图像画布的情况下，为文本任务添加 classification 与字符 span 标注。

## 需求

### 需求: 用户可创建带 body 文本的 text 任务
Web 应用应允许创建 modality 为 text 的任务，并存储用于标注的 text body。

#### 场景: 创建 text 任务
- **当** 用户创建带 body 内容的 text 任务
- **则** 任务以 modality text 创建，打开标注器时 body 可用

### 需求: 用户可进行 classification 与 span 文本标注
Web 应用应为 text modality 任务提供文本标注器，可添加 classification 与 span 标注，并通过任务 annotations API 保存。

#### 场景: 保存 classification
- **当** 用户在 text 任务上添加 classification label 并保存
- **则** 标注集包含由 API 持久化的 classification 项

#### 场景: 保存 span
- **当** 用户添加带 start 与 end offsets 的 span 并保存
- **则** 标注集包含带那些 offsets 的 span 项