# AnnoForge ML (`server/ml`)

预标注推理服务。提供 **mock-detect**、**yolo-detect**、**sam-segment**、**llm-preference** 适配器，不写业务库。

- `yolo-detect`：默认 **stub**（解码 `extra.image_b64`，按图尺寸出框）。设置 `YOLO_WEIGHTS` 并安装 `uv pip install -e ".[yolo]"` 后走 ultralytics 真推理。
- `sam-segment`：默认 **stub**（同需 `image_b64`，输出 **polygon** 候选）。设置 `SAM_WEIGHTS` 并安装 `uv pip install -e ".[sam]"` 后尝试 ultralytics SAM（失败回退 stub）。
- `llm-preference`：始终 **stub**，输出 `preference_pair` 候选（`a_ref` / `b_ref` / `chosen`）；无需权重；主 API 对 `text` / `llm_preference` 任务传 meta 文本，**不要求** `image_b64`。

**stub vs real：** YOLO/SAM 默认 stub；仅当对应 `*_WEIGHTS` 环境变量存在且可选依赖已安装时 `mode=real`。LLM 适配器目前无 real 路径。

## 安装与启动

```bash
cd server/ml
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

## 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/health` | 存活 |
| GET | `/v1/models` | 已注册模型 |
| POST | `/v1/infer` | 推理 → annotation DTO 列表 |

## 测试

```bash
cd server/ml && source .venv/bin/activate
pytest -q                 # 单元 + 接口
pytest -q tests/unit      # 仅 Mock 适配器单元测试
```

说明见 [`docs/05-测试/单元测试说明.md`](../../docs/05-测试/单元测试说明.md)。
