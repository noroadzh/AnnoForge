# Architecture Decision Records (ADR)

记录影响系统结构的重要技术决策。

## 命名约定

```text
NNNN-简短标题.md
```

- `NNNN`：四位序号，从 `0001` 起递增
- 简短标题：kebab-case 或中文短句均可，与文件内容一致
- 示例：`0001-use-fastapi-for-api.md`、`0002-minio-for-object-storage.md`

## 建议结构

```markdown
# 标题

- 状态：Proposed | Accepted | Deprecated | Superseded
- 日期：YYYY-MM-DD

## 背景
## 决策
## 后果
```

新增 ADR 时更新序号，并在 [`../00-文档清单.md`](../00-文档清单.md) 中按需补充索引。
