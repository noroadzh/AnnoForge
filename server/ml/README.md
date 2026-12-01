# AnnoForge ML (`server/ml`)

预标注推理服务。本阶段仅提供 **mock-detect** 适配器，不写业务库。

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
