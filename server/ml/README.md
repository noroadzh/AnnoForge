# AnnoForge ML (`server/ml`)

预标注推理服务。提供 **mock-detect**、**yolo-detect**、**sam-segment**、**llm-preference** 适配器，不写业务库。

- `yolo-detect`：默认 **stub**（解码 `extra.image_b64`，按图尺寸出框）。设置 `YOLO_WEIGHTS` 并安装 `uv pip install -e ".[yolo]"` 后走 ultralytics 真推理。
- `sam-segment`：默认 **stub**（同需 `image_b64`，输出 **polygon** 候选）。设置 `SAM_WEIGHTS` 并安装 `uv pip install -e ".[sam]"` 后尝试 ultralytics SAM（失败回退 stub）。
- `llm-preference`：默认 **stub**（`preference_pair`）；设置 `LLM_BASE_URL` + `LLM_API_KEY` 后走 OpenAI 兼容 **real**。主 API 对 `text` / `llm_preference` 传 meta 文本，**不要求** `image_b64`。

**stub vs real：** YOLO/SAM 默认 stub，配置 `*_WEIGHTS` 且安装可选依赖后 `mode=real`。LLM 在配置 `LLM_*` 后为 `mode=real`，否则 stub。

### Compose 开 real（可选）

```bash
# 仓库根 .env 或导出：
export YOLO_WEIGHTS=/absolute/path/to/yolov8n.pt
export SAM_WEIGHTS=/absolute/path/to/sam_b.pt
# ml 镜像内需 `uv pip install -e ".[yolo]"` / `".[sam]"`（可改 Dockerfile）
docker compose up -d --build ml
curl -s http://127.0.0.1:8001/v1/models | jq .
# 期望 yolo-detect / sam-segment 的 mode 为 real
```

主 API `GET /api/v1/ml/models` 透传上述列表；Web 预标注选择器展示 `(stub|real)`，Annotator 在 stub 时提示。

## 安装与启动

```bash
cd server/ml
uv venv .venv && source .venv/bin/activate
uv pip install -e ".[dev]"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

## OpenAPI 归档

快照由仓库根脚本一并写出：`docs/02-需求与设计/openapi/annoforge-ml.v1.json`。

```bash
server/api/.venv/bin/python server/api/scripts/export_openapi.py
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
