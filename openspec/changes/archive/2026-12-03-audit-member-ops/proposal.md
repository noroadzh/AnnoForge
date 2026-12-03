# Proposal

## Why
成员增删改角色属敏感权限操作，尚未进审计。

## What Changes
- 审计：`member.add` / `member.role` / `member.remove`
- Out of scope：邮件邀请、SSO

## Capabilities
### Modified
- `audit-log`
