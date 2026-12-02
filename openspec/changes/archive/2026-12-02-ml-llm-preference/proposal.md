# Proposal

## Why

F-ML-04 要求可插拔对接 LLM；现仅有 mock/yolo/sam。先落地 stub `llm-preference`，产出可存储的 preference_pair 候选。

## What Changes

- ML：`llm-preference` stub 适配器（preference_pair）
- Web：fallback 模型列表 + 非几何标注 opaque 透传（Accept/Discard 可用；画布不绘制）

## Capabilities

### New Capabilities

- （无）

### Modified Capabilities

- `ml-infer`: 列出并推理 `llm-preference`
- `web-prelabel-ui`: fallback 含 llm-preference；候选含非几何类型

## Impact

- **In scope:** `server/ml/`、`web/`（透传 + fallback）
- **Out of scope:** 真实 LLM 权重、偏好对比 UI、改 worker
