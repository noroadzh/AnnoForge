# web-project-settings 实现计划

> **OpenSpec 变更：** `openspec/changes/web-project-settings/`  
> **面向 Agent 执行者：** 必须子技能：subagent-driven-development 或 executing-plans。

**目标：** 项目设置 UI：成员、标签 schema、标注 JSON 导出。

**架构：** 新设置页 + Ant Tabs；薄 API 模块；页内局部状态；blob 下载。

**技术栈：** 现有 React/Ant/Vite 技术栈。

## 全局约束

- 仅 `web/`；消费现有 API
- Labels 编辑器：`definition.labels` 下 `{id,name}` 列表
- 验证：`cd web && npm test && npm run build`

## 文件地图

| Path | 职责 |
|------|------|
| `web/src/api/members.ts` | list/add/patch/delete |
| `web/src/api/labelSchema.ts` | get/put |
| `web/src/api/export.ts` | fetch export JSON |
| `web/src/pages/ProjectSettingsPage.tsx` | 标签页 UI |
| `web/src/App.tsx` | 路由 |
| `web/src/pages/ProjectDetailPage.tsx` | 设置入口 |

---

### Task 1：API helpers + 测试

- [x] members/labelSchema/export 模块
- [x] helper 测试：`buildLabelDefinition` / `exportFilename`

### Task 2：Settings 页面

- [x] Members / Labels / Export 标签页
- [x] 路由 `/projects/:projectId/settings`

### Task 3：文档 + OpenSpec checkboxes

- [x] `web/README.md` 路由；勾选 OpenSpec tasks；`npm test` + `npm run build` 通过

## 规格覆盖

| Capability | 任务 |
|------------|-------|
| `web-project-members` | 1–2 |
| `web-label-schema-ui` | 1–2 |
| `web-export-ui` | 1–2 |