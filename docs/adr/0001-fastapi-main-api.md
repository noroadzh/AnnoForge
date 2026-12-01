# 采用 FastAPI 作为主 API 框架

- 状态：Accepted
- 日期：2026-11-30

## 背景

需要异步高性能的 Python API，承载标注 CRUD、WebSocket 与预标注编排。

## 决策

主服务 `server/api` 使用 **FastAPI**（而非 Django + DRF）。

## 后果

- 利：原生 async、OpenAPI 生成、与 pydantic 契合  
- 弊：管理后台、ORM 生态需自行选型（SQLAlchemy 等）  
