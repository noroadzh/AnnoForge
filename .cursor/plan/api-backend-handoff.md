# api-backend-handoff 实现计划

> **OpenSpec 变更：** `openspec/changes/archive/2026-12-01-api-backend-handoff/`  
> （实现时为 `openspec/changes/api-backend-handoff/`；已 archive + sync 至 `openspec/specs/`）  
> **面向 Agent 执行者：** 必选子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans，按任务逐步落实本计划。步骤使用复选框语法以便跟踪。  
> **说明：** 本文件为事后按 writing-plans 标准补写的可执行计划（实现已完成，步骤均勾选）。后续变更禁止再跳过 brainstorm → propose → 本类 plan → apply。

**目标：** 补齐后端联调交付面：项目成员/角色、标注导出、`/ready`、基础 WebSocket、Docker Compose，使前端可对着稳定契约开工。

**架构：** 在现有 `server/api` 分层（routes → services → repositories）上扩展成员与权限；进程内 `ProjectHub` 做 WS 广播；`/ready` 探测 DB；根目录 Compose 编排 postgres/redis/minio/api/worker/ml。角色阶梯 viewer < annotator < admin，写路径统一 `ProjectService.require_role`。

**技术栈：** FastAPI、SQLAlchemy async、JWT、Celery、httpx/pytest、Docker Compose。

## 全局约束

- 只改 `server/api/`、`server/ml/Dockerfile`、根 `docker-compose.yml`、文档与 OpenSpec；不改 `web/`
- 角色仅 `viewer` | `annotator` | `admin`；写操作（标注/上传/预标注/状态）≥ annotator；成员与 label-schema PUT ≥ admin
- 添加成员按**已注册用户 email**，不新建账号
- WS 路径：`/api/v1/ws?token=<jwt>`，客户端发 `{"action":"subscribe","project_id":"..."}`
- 本地测试：`cd server/api && source .venv/bin/activate && pytest -q`
- 媒体默认可仍为 local；Compose 环境用 MinIO

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/api/app/core/roles.py` | `ROLE_ORDER` / `role_at_least` |
| `server/api/app/services/project_service.py` | `require_role`、成员 CRUD |
| `server/api/app/repositories/project_repo.py` | `list/add/delete_membership` |
| `server/api/app/api/schemas/members.py` | Member DTO |
| `server/api/app/api/routes/members.py` | 成员 HTTP |
| `server/api/app/api/routes/export.py` | 标注导出 |
| `server/api/app/api/routes/ready.py` | `GET /ready` |
| `server/api/app/realtime/hub.py` | 进程内广播 |
| `server/api/app/api/routes/ws.py` | WebSocket |
| `server/api/app/api/router.py` / `main.py` | 挂载路由 |
| `server/api/app/services/task_service.py` 等 | 写路径鉴权 + 广播钩子 |
| `docker-compose.yml`、`server/api/Dockerfile`、`server/ml/Dockerfile` | 本地编排 |
| `server/api/tests/test_handoff.py` | 集成验收 |
| `server/api/tests/unit/test_roles.py`、`test_hub.py` | 单元 |

---

### Task 1: 角色辅助

**文件：**
- Create: `server/api/app/core/roles.py`
- Test: `server/api/tests/unit/test_roles.py`

**接口：**
- 产出：`ROLE_ORDER: dict[str, int]`, `ALLOWED_ROLES: frozenset[str]`, `role_at_least(role: str, minimum: str) -> bool`

- [x] **步骤 1：编写失败测试**

```python
from app.core.roles import role_at_least

def test_role_ordering() -> None:
    assert role_at_least("admin", "viewer")
    assert role_at_least("annotator", "annotator")
    assert not role_at_least("viewer", "annotator")
    assert not role_at_least("unknown", "viewer")
```

- [x] **步骤 2：运行测试确认失败**

Run: `cd server/api && pytest -q tests/unit/test_roles.py -v`  
Expected: FAIL (module missing)

- [x] **步骤 3：编写最小实现**

```python
ROLE_ORDER = {"viewer": 0, "annotator": 1, "admin": 2}
ALLOWED_ROLES = frozenset(ROLE_ORDER)

def role_at_least(role: str, minimum: str) -> bool:
    return ROLE_ORDER.get(role, -1) >= ROLE_ORDER.get(minimum, 999)
```

- [x] **步骤 4：运行测试确认通过**

Run: `pytest -q tests/unit/test_roles.py`  
Expected: PASS

- [x] **步骤 5：Commit**（本切片合并进最终 handoff commit）

---

### Task 2: 项目成员 repository + service

**文件：**
- Modify: `server/api/app/repositories/project_repo.py`
- Modify: `server/api/app/services/project_service.py`
- Create: `server/api/app/api/schemas/members.py`
- Create: `server/api/app/api/routes/members.py`
- Modify: `server/api/app/api/router.py`
- Test: `server/api/tests/test_handoff.py`（members 部分）

**接口：**
- 消费：`role_at_least`, `ALLOWED_ROLES`, existing `Membership` / `UserRepository.get_by_email`
- 产出：
  - `ProjectRepository.list_memberships(project_id) -> list[Membership]`
  - `ProjectRepository.add_membership(membership) -> Membership`
  - `ProjectRepository.delete_membership(membership) -> None`
  - `ProjectService.require_role(user, project_id, minimum) -> Membership`
  - `ProjectService.list_members / add_member / update_member_role / remove_member`
  - HTTP: `GET|POST /api/v1/projects/{id}/members`, `PATCH|DELETE .../members/{user_id}`

- [x] **步骤 1：扩展 repository**

```python
async def list_memberships(self, project_id: UUID) -> list[Membership]:
    stmt = select(Membership).where(Membership.project_id == project_id)
    result = await self.db.execute(stmt)
    return list(result.scalars().all())

async def add_membership(self, membership: Membership) -> Membership:
    self.db.add(membership)
    await self.db.flush()
    return membership

async def delete_membership(self, membership: Membership) -> None:
    await self.db.delete(membership)
    await self.db.flush()
```

- [x] **步骤 2：Service 方法**

- `require_role`: `get_accessible` 后比较 `role_at_least`
- `add_member`: admin；email 查用户；已存在 → 409；`role not in ALLOWED_ROLES` → 422
- `remove_member`: 禁止移除自己 → 422

- [x] **步骤 3：Routes + schemas + router include**

`MemberAdd(email, role)`, `MemberRoleUpdate(role)`, `MemberOut(user_id, email, role)`

- [x] **步骤 4：先失败再通过集成断言**（见 Task 6 `test_members_roles_and_export`）

- [x] **步骤 5：Commit**

---

### Task 3: 写路径强制角色

**文件：**
- Modify: `server/api/app/services/task_service.py`（create / update_status / replace annotations / accept_prelabel）
- Modify: `server/api/app/services/prelabel_service.py`（create / retry）
- Modify: `server/api/app/services/label_schema_service.py`（put → admin）
- Modify: `server/api/app/api/routes/media.py`（upload 前 `require_role(..., "annotator")`）

**接口：**
- 消费：`ProjectService.require_role`
- 产出：viewer 写标注 → 403；annotator+ 写成功

- [x] **步骤 1：在变更路径用 `require_role(..., "annotator"|"admin")` 替换 `get_accessible`**
- [x] **步骤 2：读路径保持 `get_accessible` / viewer**
- [x] **步骤 3：handoff 测试覆盖（viewer create task 403；promote 后 PUT 200）**
- [x] **步骤 4：Commit**

---

### Task 4: 标注导出 + `/ready`

**文件：**
- Create: `server/api/app/api/routes/export.py`
- Create: `server/api/app/api/routes/ready.py`
- Modify: `server/api/app/api/router.py`（export）
- Modify: `server/api/app/main.py`（ready 挂在根，与 `/health` 同级）

**接口：**
- `GET /api/v1/projects/{project_id}/export/annotations` → `{project_id, tasks:[{id, modality, status, media_key, annotation_version, annotations:[...]}]}`
- `GET /ready` → 200 `{"status":"ready"}` 或 503 `{"status":"not_ready","error":...}`

- [x] **步骤 1：Export 使用 `require_role(..., "viewer")` + `TaskRepository.list_by_project` / `get_with_annotations`**
- [x] **步骤 2：Ready 经 `get_engine()` 执行 `SELECT 1`**
- [x] **步骤 3：测试在 `test_handoff.py::test_ready` + members 测试中的 export 断言**
- [x] **步骤 4：Commit**

---

### Task 5: WebSocket hub + subscribe + 广播钩子

**文件：**
- Create: `server/api/app/realtime/__init__.py`
- Create: `server/api/app/realtime/hub.py`
- Create: `server/api/app/api/routes/ws.py`
- Modify: `server/api/app/api/router.py`（include ws → `/api/v1/ws`）
- Modify: `server/api/app/services/task_service.py`（annotation replace 后 broadcast）
- Modify: `server/api/workers/tasks_prelabel.py`（job succeeded 后 broadcast）
- Test: `server/api/tests/unit/test_hub.py`, `test_handoff.py::test_websocket_subscribe`

**接口：**
- `ProjectHub.connect/disconnect/broadcast(project_id, event: dict)`
- Events: `{"type":"annotation.updated","task_id","version"}`, `{"type":"prelabel.done","job_id","status"}`
- WS auth: query `token` → `decode_access_token`；subscribe 前 `get_accessible`

- [x] **步骤 1：hub 死 socket 移除单元测试**

```python
@pytest.mark.asyncio
async def test_hub_broadcast_skips_dead_sockets() -> None:
    hub = ProjectHub()
    # connect good + bad (send_text raises); broadcast; assert bad removed
```

- [x] **步骤 2：实现 hub**
- [x] **步骤 3：WS 路由 — invalid token close 4401；subscribe JSON；AppError → error message JSON**
- [x] **步骤 4：用 `TestClient.websocket_connect` 做集成 subscribe**
- [x] **步骤 5：Commit**

---

### Task 6: Docker Compose + Dockerfiles + 文档 + 全量测试

**文件：**
- Create: `docker-compose.yml`
- Create: `server/api/Dockerfile`
- Create: `server/ml/Dockerfile`
- Modify: `README.md`, `server/api/README.md`

**接口：**
- Services: `postgres`, `redis`, `minio`, `ml`, `api`, `worker`
- 文档说明：`docker compose up --build`；API `:8000`，ML `:8001`

- [x] **步骤 1：Compose env 连接 DB/Redis/Celery/MinIO/ML 的 `ANNOFORGE_*`**
- [x] **步骤 2：API/ML Dockerfiles 使用 `uv pip install --system -e .` + uvicorn/celery CMD**
- [x] **步骤 3：README 表格补成员/导出/ready/WS**
- [x] **步骤 4：全量测试**

Run: `cd server/api && pytest -q`  
Expected: `20 passed`

- [x] **步骤 5：Commit** `Complete backend handoff: members, export, ready, WebSocket, Compose.`

---

### Task 7: OpenSpec archive + sync

**文件：**
- Sync ADDED → `openspec/specs/{project-members,annotation-export,service-ready,realtime-events,local-compose}/spec.md`
- Move change → `openspec/changes/archive/2026-12-01-api-backend-handoff/`

- [x] **步骤 1：勾选全部 tasks.md 复选框**
- [x] **步骤 2：从 delta 同步主规格**
- [x] **步骤 3：Archive 目录迁移**
- [x] **步骤 4：Push**（本地 commit `3962026`；远程 push 待用户确认）

---

## 规格覆盖清单

| OpenSpec 能力 | 任务 |
|---------------------|------|
| `project-members` | 1–3, 6 |
| `annotation-export` | 4, 6 |
| `service-ready` | 4, 6 |
| `realtime-events` | 5, 6 |
| `local-compose` | 6 |

## 自检

- 无 TBD/占位步骤
- 路由与 design.md 一致：export / ready / `/api/v1/ws?token=`
- 角色写路径与 design decisions 一致