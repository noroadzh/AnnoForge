# AnnoForge API (`server/api`)

主 FastAPI 服务骨架。当前仅提供 `GET /health`；Postgres / Redis / MinIO / Celery 配置为占位，未实际连接。

## 要求

- Python ≥ 3.11

## 安装

推荐 [uv](https://github.com/astral-sh/uv)（本机若无系统 `pip`/`venv` 时更省事）：

```bash
cd server/api
uv venv .venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

或标准 venv + pip：

```bash
cd server/api
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## 启动

```bash
cd server/api
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

健康检查：`GET http://127.0.0.1:8000/health` → `{"status":"ok"}`

## 测试

```bash
cd server/api
source .venv/bin/activate
pytest
```

## 布局

```text
app/
  main.py              # FastAPI 工厂
  core/settings.py     # pydantic-settings（含 infra 占位）
  api/routes/health.py
  services/            # 业务逻辑（占位）
  repositories/        # 数据访问（占位）
tests/
```
