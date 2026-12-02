# Proposal

## Why

F-TXT-01 要求文本分类与 span；任务已可建 modality=text，但标注页仍是图像画布。

## What Changes

- 创建文本任务时可写入 `meta_json.text`
- Annotator 对 text 模态展示文本面板：分类 + 可选 span，复用 annotations API

## Capabilities

### New Capabilities

- `web-text-annotator`: 浏览器侧文本分类/span 标注

### Modified Capabilities

- （无）

## Impact

- **In scope:** `web/`（+ 既有 create meta 字段）
- **Out of scope:** 视频/音频、NER 高级 UI、Fabric 文本
