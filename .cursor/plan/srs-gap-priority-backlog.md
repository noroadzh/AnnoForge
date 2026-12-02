# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-02

## 跳过（需产品强制选择）

- F-IMG-02 像素掩膜 vs 多边形近似（当前仅多边形）
- F-VID-01 / F-AUD-01 交互与数据模型
- F-COL-02 锁 vs OT
- M4 K8s 清单
- F-LLM-01 导出对齐哪家评测规范（UI 最小片可不依赖）

## 执行顺序（可关闭）

| 序 | Pri | ID | 切片 | 状态 |
|----|-----|-----|------|------|
| 1 | P0 | F-AUTH-02 | Web 角色门禁：viewer 只读；annotator 不可管理成员/归档/标签写 | 完成 |
| 2 | P0 | F-PRJ-03 | 任务状态 `prelabeled` + 列表筛选；预标注成功写状态 | 完成 |
| 3 | P0 | F-ML-01 | 项目页批量预标注（多 taskIds） | 完成 |
| 4 | P0 | F-IMG-05 | 标注 debounce 自动保存 | 完成 |
| 5 | P1 | F-COL-01 / F-ML-02 | 预标注失败 WS；retry API 测试 | 完成（fail WS） |
| 6 | P1 | F-LLM-01 | 最小成对偏好 UI（preference_pair） | 待办 |
| 7 | P0 | F-PRJ-02 | 服务端 zip/多文件导入（客户端循环已有，降优） | 待办 |
| 8 | P0 | F-ML-04 | 真实权重文档/开关；非图预标注路径 | 待办 |

每片：OpenSpec propose → `.cursor/plan` → TDD 实现 → archive → commit/push。
