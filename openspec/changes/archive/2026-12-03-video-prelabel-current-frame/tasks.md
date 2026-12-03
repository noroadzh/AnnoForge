# Tasks

## 1. API 抽帧与 stamp

- [x] 1.1 单元测试：`extract_frame_at` / `build_infer_input` 带 `frame_time`；先红后绿。验证：`cd server/api && .venv/bin/python -m pytest tests/unit/test_prelabel_infer_input.py -q`
- [x] 1.2 实现 seek 抽帧；worker 读 `params.times` 并给几何候选 stamp `t`。验证：相关单测 + 既有 prelabel 测通过

## 2. Web 传参

- [x] 2.1 `prelabel` API/store 支持 `params`；AnnotatorPage 视频传 `times: [currentTime]`。验证：`cd web && npm test -- --run`（含 store/API 测若有）

## 3. 收尾

- [x] 3.1 更新 backlog；全量相关测试通过
