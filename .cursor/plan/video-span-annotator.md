# video-span-annotator 实现计划

> **OpenSpec:** `openspec/changes/video-span-annotator/`  
> **面向 Agent 执行者：** 必选子技能：subagent-driven-development 或 executing-plans。步骤使用复选框（`- [ ]`）语法以便跟踪。

**目标：** 视频区间标注（`ann_type: video_span`，`{t_start,t_end}`）及 Annotator UI，经 annotations API 持久化。

## 步骤

- [x] helpers TDD
- [x] UI
- [x] 归档