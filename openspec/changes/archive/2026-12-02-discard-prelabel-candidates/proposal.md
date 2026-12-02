# Proposal

## Why

F-ML-03 要求候选可接受/修改/丢弃；接受与修改已有，缺少显式丢弃预标注候选。

## What Changes

- `POST /tasks/{id}/annotations/discard-prelabel`：删除 `status=candidate` 行（可选 id 过滤），版本 +1
- Annotator 增加 Discard candidates 按钮（镜像 Accept）

## Capabilities

### New Capabilities

- `discard-prelabel`: 丢弃任务上的预标注候选

### Modified Capabilities

- `web-prelabel-ui`: 增加丢弃候选控件

## Impact

- **In scope:** `server/api/`、`web/`
- **Out of scope:** soft-reject 状态、`server/ml/`、批量跨任务丢弃
