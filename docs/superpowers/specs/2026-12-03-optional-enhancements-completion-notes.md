# 可选增强 O2–O8 完成说明

- 日期：2026-12-03
- 状态：已验证；OpenSpec 已归档；见 git 提交
- 程序设计：[2026-12-03-optional-enhancements-program-design.md](./2026-12-03-optional-enhancements-program-design.md)

## 交付摘要

| 切片 | 关键落点 |
|------|----------|
| O2 | `web/e2e/smoke.spec.ts`、`playwright.config.ts`、`npm run test:e2e`（无 `E2E_BASE_URL` 则 skip）；Vitest `exclude: e2e/**`；smoke 建 text 任务并打开 `/tasks/:id`（对照 OpenSpec annotator 路径） |
| O3 | `server/api/app/services/email_service.py`；任务指派/质检后发送；默认 console |
| O4 | `GET/PATCH /api/v1/admin/*`；`web` `/admin`；`ANNOFORGE_PLATFORM_ADMIN_EMAILS` |
| O5 | `server/ml/app/adapters/llm.py` real 路径；`LLM_*` env；ADR 0010 |
| O6 | `ann_type: mask` + PNG 上传；ADR 0009 |
| O7 | `/api/v1/auth/oidc/*`；登录页 SSO 按钮；ADR 0011（callback 为起步实现） |
| O8 | ADR 0012：正式不做 OT，保留 soft lock |

## 本地已跑（实现侧烟测，非正式验收）

| 套件 | 结果 |
|------|------|
| `server/api` `.venv/bin/pytest -q` | 112 passed |
| `web` `npm test` | 104 passed（31 files；已排除 `e2e/**`） |
| `web` `npm run test:e2e` | 1 skipped（无 `E2E_BASE_URL`） |

## 建议你正式验证时

```bash
cd server/api && .venv/bin/pytest -q
cd web && npm test && npm run test:e2e   # 有栈时设 E2E_BASE_URL
# 可选：ANNOFORGE_PLATFORM_ADMIN_EMAILS 后访问 /admin
```

## 归档

| 切片 | 归档路径 | specs |
|------|----------|-------|
| O2 | `openspec/changes/archive/2026-12-03-e2e-smoke-playwright` | synced → `web-e2e-smoke` |
| O3–O8 | 同日 `archive/2026-12-03-*` | `--skip-specs`（占位 delta；行为见 ADR / 完成说明） |
