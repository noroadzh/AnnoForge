# AnnoForge Web

React + TypeScript frontend (Vite). Slice A: auth + project/task navigation (no canvas yet).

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
- `/projects`, `/projects/:id` (task list + create with modality / media_key)
