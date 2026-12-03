# ml-llm-preference 实现计划

> **OpenSpec 变更：** `openspec/changes/ml-llm-preference/`

**目标：** 桩 `llm-preference` 适配器 + Web fallback/不透明候选。

## 文件地图

| 路径 | 职责 |
|------|------|
| `server/ml/app/adapters/llm.py` | stub |
| registry + tests | |
| `web/src/types/prelabel.ts` | fallback |
| ShapeSerializer + AnnotatorPage | opaque merge |

---

- [ ] ML
- [ ] Web
- [ ] 勾选