# 预标注独立为 server/ml 服务

- 状态：Accepted
- 日期：2026-11-30

## 背景

YOLO/SAM/LLM 等推理与业务生命周期不同，需独立扩缩，且避免模型进程污染业务 API。

## 决策

- 预标注放在 `server/ml/` 独立 FastAPI  
- `server/api` 经 HTTP/队列编排；**ml 不承载业务 CRUD**，不写业务权威库  
- Python 代码仍全部在 `server/` 下，不设顶层 `ml-service/`

## 后果

- 利：边界清晰、可独立部署与扩缩  
- 弊：需维护服务间契约与网络策略  
