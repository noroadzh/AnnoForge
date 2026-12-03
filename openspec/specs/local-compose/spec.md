# local-compose 规格

## 目的

文档化并提供 Docker Compose 定义，以便 API、worker、ML 服务及依赖可一并启动，用于本地集成。

## 需求

### 需求：Compose 文件定义核心后端服务
仓库应包含 Docker Compose 文件，定义 postgres、redis、minio、api、worker、ml 服务，并在适用处配置 healthchecks。

#### 场景：Compose 文件存在
- **当** 开发者检查仓库根目录
- **则** 存在 docker-compose.yml，列出 api、worker、ml、postgres、redis、minio

### 需求：Compose 包含 nginx 后的 Web 前端
Docker Compose 栈应包含 web 服务，提供构建后的 SPA，并将 API 路由（含 WebSocket）反向代理至 api 服务。

#### 场景：定义 Web 服务
- **当** 开发者检查 docker-compose.yml
- **则** 存在从 web/ 构建的 web 服务，暴露 HTTP 端口提供 SPA 与 /api 代理