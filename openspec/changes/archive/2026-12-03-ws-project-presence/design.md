# Design

## Context
Hub 现仅存 WebSocket 集合，无用户元数据。

## Decisions
1. `hub.connect(project_id, ws, member={user_id, email})`；disconnect 后 `presence_members` 去重广播。
2. 事件：`{type:"presence.update", project_id, users:[{user_id,email}]}`。
3. 多副本 API 不共享 presence（诚实限制）；与现有 local hub 一致。

## Non-Goals
光标、Redis presence、任务级「正在看」。
