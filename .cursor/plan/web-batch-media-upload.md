# web-batch-media-upload 实现计划

> **OpenSpec 变更：** `openspec/changes/web-batch-media-upload/`  
> **面向代理工作者：** 必选子技能：subagent-driven-development 或 executing-plans。

**目标：** 项目页多选图像上传，经既有上传 API 顺序调用。

**架构：** `uploadProjectMediaBatch` 辅助函数；ProjectDetailPage `multiple` Upload；toast + reload。

**技术栈：** 既有 React/Ant upload + media API。

## 全局约束

- 仅 `web/`；无新后端
- 顺序上传；部分失败继续
- 验证：`cd web && npm test && npm run build`

## 文件映射

| 路径 | 职责 |
|------|------|
| `web/src/api/media.ts` | batch helper |
| `web/src/api/media.test.ts` | Vitest |
| `web/src/pages/ProjectDetailPage.tsx` | multiple Upload |
| `web/README.md` | 说明批量上传 |

---

### 任务 1：辅助函数（TDD）

- [x] `uploadProjectMediaBatch` 成功/失败汇总测试

### 任务 2：UI + 验证

- [x] 多选上传接入
- [x] `npm test` + `npm run build`

### 任务 3：文档 + 勾选

- [x] README；勾选 tasks

## 规格覆盖

| 能力 | 任务 |
|------------|-------|
| `web-media-upload` | 1–2 |