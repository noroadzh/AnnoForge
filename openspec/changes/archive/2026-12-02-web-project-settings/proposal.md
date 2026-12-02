# Proposal

## Why

概要设计要求「项目设置（成员、标签）」；后端成员/标签体系/导出 API 已就绪，但前端仍无法配置成员与标签或下载导出，管理员闭环不完整。

## What Changes

- 项目设置页：成员列表/添加/改角色/移除
- 标签体系：查看与保存 `definition` JSON（简化编辑器：labels 列表 id/name）
- 导出：下载项目标注 JSON（现有 export API）
- 从项目详情进入设置；非 admin 写操作失败时提示

## Capabilities

### New Capabilities

- `web-project-members`: 浏览器侧项目成员管理
- `web-label-schema-ui`: 浏览器侧标签体系查看/保存
- `web-export-ui`: 浏览器侧触发标注 JSON 导出下载

### Modified Capabilities

- （无）

## Impact

- **In scope:** `web/` only（消费既有 API）
- **Out of scope:** polygon/pan-zoom、COCO 多格式、审计、服务端变更
