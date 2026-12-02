# AnnoForge Web

React + TypeScript frontend (Vite). Auth, project/task navigation, and image bbox annotator (Fabric.js).

## Setup

```bash
cd web
npm install
```

## Dev (needs API on :8000)

```bash
# terminal A — API
cd server/api && source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# terminal B — web
cd web && npm run dev
```

Open `http://localhost:5173`. Vite proxies `/api`, `/health`, `/ready` → `http://127.0.0.1:8000`.

## Scripts

| Command | Description |
|---------|-------------|
| `npm run dev` | Dev server |
| `npm test` | Vitest unit tests |
| `npm run build` | Production build |

## Routes

- `/login`, `/register`
- `/projects`, `/projects/:id` (task list with status filter / inline status edit + create)
- `/projects/:projectId/settings` — members, label schema, annotation JSON export
- `/projects/:projectId/tasks/:taskId` — image annotator (bbox + polygon, pan/zoom/fit)

### Annotator image source

Resolution order: **Image URL override** → `http(s)` `media_key` → authenticated `GET /api/v1/tasks/{id}/media` (blob URL) → `/placeholder.svg`.

Project page **Upload images** supports multi-select; each file posts to `POST /api/v1/projects/{id}/media/upload` sequentially, then refreshes the task list (partial failures are reported).

### Prelabel + WebSocket

- Model Select loads `GET /api/v1/ml/models` (fallback `mock-detect` / `yolo-detect`); **Run prelabel** posts a job for the open task.
- Failed jobs show error + **Retry** (`POST /api/v1/prelabel-jobs/{id}/retry`).
- **Accept candidates** calls `POST /api/v1/tasks/{id}/annotations/accept-prelabel`.
- Annotator opens `WS /api/v1/ws?token=` (Vite proxies with `ws: true`) and toasts `prelabel.done` / `annotation.updated`.
