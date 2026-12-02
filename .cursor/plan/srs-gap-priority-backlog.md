# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-02

## 跳过 / 延后

- F-AUD-01 波形+区间（P2）
- F-COL-02 锁 vs OT（保持乐观版本冲突）
- M4 K8s（Compose/nginx 后再做）
- 像素掩膜（已默认多边形近似，见 ADR 0005）

## 已确认默认并推进

- F-IMG-02 → 多边形近似（完成）
- F-VID-01 → 最小视频片（完成）
- F-PRJ-02 → zip 导入（完成）
- F-ML-04 → stub/real 契约 + 非图预标注（完成）

## 执行顺序（可关闭）

| 序 | Pri | ID | 切片 | 状态 |
|----|-----|-----|------|------|
| 1 | P0 | F-AUTH-02 | Web 角色门禁：viewer 只读；annotator 不可管理成员/归档/标签写 | 完成 |
| 2 | P0 | F-PRJ-03 | 任务状态 `prelabeled` + 列表筛选；预标注成功写状态 | 完成 |
| 3 | P0 | F-ML-01 | 项目页批量预标注（多 taskIds） | 完成 |
| 4 | P0 | F-IMG-05 | 标注 debounce 自动保存 | 完成 |
| 5 | P1 | F-COL-01 / F-ML-02 | 预标注失败 WS；retry API 测试 | 完成（fail WS） |
| 6 | P1 | F-LLM-01 | 最小成对偏好 UI（preference_pair） | 完成 |
| 7 | P0 | F-PRJ-02 | 服务端 zip/多文件导入（客户端循环已有，降优） | 待办 |
| 8 | P0 | F-ML-04 | 真实权重文档/开关；非图预标注路径 | 待办 |

每片：OpenSpec propose → `.cursor/plan` → TDD 实现 → archive → commit/push。
