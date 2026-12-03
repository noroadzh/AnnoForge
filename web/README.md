# AnnoForge Web

React + TypeScript 前端（Vite）。覆盖认证、项目/任务导航，以及基于 Fabric.js 的图像 bbox 标注。

## 安装

```bash
cd web
npm install
```

## 本地开发（需 API 监听 :8000）

```bash
# 终端 A — API
cd server/api && source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 终端 B — web
cd web && npm run dev
```

浏览器打开 `http://localhost:5173`。Vite 会将 `/api`、`/health`、`/ready` 代理到 `http://127.0.0.1:8000`。

## 脚本

| 命令 | 说明 |
|------|------|
| `npm run dev` | 开发服务器 |
| `npm test` | Vitest 单元测试 |
| `npm run build` | 生产构建 |

## 路由

- `/login`、`/register`
- `/projects`、`/projects/:id`（任务列表：状态筛选 / 行内改状态 + 创建）
- `/projects/:projectId/settings` — 成员、标签 schema、标注 JSON 导出
- `/projects/:projectId/tasks/:taskId` — 图像标注器（bbox + 多边形，平移/缩放/适配）；History 支持相对当前画布的修订叠画对比

### 标注器图片来源

解析顺序：**Image URL 覆盖** → `http(s)` 形式的 `media_key` → 鉴权 `GET /api/v1/tasks/{id}/media`（blob URL）→ `/placeholder.svg`。

项目页 **Upload images** 支持多选；每个文件依次 `POST /api/v1/projects/{id}/media/upload`，随后刷新任务列表（部分失败会提示）。

### 预标注 + WebSocket

- 模型下拉加载 `GET /api/v1/ml/models`（回退 `mock-detect` / `yolo-detect`）；**Run prelabel** 为当前任务创建作业。
- 失败作业展示错误并可 **Retry**（`POST /api/v1/prelabel-jobs/{id}/retry`）。
- **Accept candidates** 调用 `POST /api/v1/tasks/{id}/annotations/accept-prelabel`。
- 标注页连接 `WS /api/v1/ws?token=`（Vite `ws: true` 代理），并 toast `prelabel.done` / `annotation.updated`。
