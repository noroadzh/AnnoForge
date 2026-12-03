# web-prelabel-ws 实现计划

> **OpenSpec 变更：** `openspec/changes/web-prelabel-ws/`  
> **面向 Agent 执行者：** 必须子技能：subagent-driven-development 或 executing-plans。

**目标：** 标注页预标注触发/采纳 + 项目 WebSocket 通知/刷新（切片 C）。

**架构：** `prelabelStore` 创建/轮询作业；`useProjectSocket` 以 JWT 订阅；AnnotatorPage 按钮 + 候选描边样式；轮询与 WS 均可完成 UX。

**技术栈：** 现有 web + 原生 WebSocket；Ant `message`/`notification`。

## 全局约束

- 仅 `web/`；模型默认 `mock-detect`
- 不改服务端；YAGNI：WS 先仅在 AnnotatorPage
- 验证：`cd web && npm test && npm run build`

## 文件地图

| Path | 职责 |
|------|------|
| `web/src/api/prelabel.ts` | create/get/retry/accept 封装 |
| `web/src/stores/prelabelStore.ts` | job 状态 + 轮询 |
| `web/src/realtime/projectSocket.ts` | WS 连接/订阅/解析 |
| `web/src/realtime/useProjectSocket.ts` | React hook |
| `web/src/pages/AnnotatorPage.tsx` | UI 接线 |
| `web/src/features/annotation/*` | 候选样式 |
| `web/vite.config.ts` | `/api` 上 `ws: true` |

---

### Task 1：Prelabel API + store（TDD）

- [x] 类型 + `createJob` / `getJob` / `acceptPrelabel`
- [x] Store 测试：create 设置 job；轮询标记 succeeded
- [x] `npm test` 通过

### Task 2：WS helper（TDD）

- [x] 解析 `prelabel.done` / `annotation.updated`
- [x] Hook 连接 `ws://${host}/api/v1/ws?token=`
- [x] Vite proxy `ws: true`

### Task 3：Annotator UI

- [x] Run / Accept / 状态文案；候选虚线描边
- [x] 事件 → toast + 任务匹配时 `annotationStore.load`
- [x] README + 勾选 OpenSpec checkboxes
- [x] `npm test && npm run build`

## 规格覆盖

| Capability | 任务 |
|------------|-------|
| `web-prelabel-ui` | 1, 3 |
| `web-realtime-ui` | 2, 3 |