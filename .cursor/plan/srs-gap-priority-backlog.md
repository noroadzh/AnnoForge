# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-02

## 跳过 / 延后

- F-COL-02 OT（仅 soft lock + 乐观版本，不做 OT）
- 像素掩膜（已默认多边形近似，见 ADR 0005）
- 真 LLM 权重

## 已确认默认并推进

- F-IMG-02 → 多边形近似（完成）
- F-VID-01 → 最小视频片（完成）
- F-PRJ-02 → zip 导入（完成）
- F-ML-04 → stub/real 契约 + 非图预标注（完成）
- M4 → 最小 K8s 清单（完成）
- F-COL-02 → DB soft lock claim/heartbeat/release（完成）

## 执行顺序（可关闭）

| 序 | Pri | ID | 切片 | 状态 |
|----|-----|-----|------|------|
| 1 | P0 | F-AUTH-02 | Web 角色门禁 | 完成 |
| 2 | P0 | F-PRJ-03 | 任务状态 `prelabeled` + 列表筛选 | 完成 |
| 3 | P0 | F-ML-01 | 项目页批量预标注 | 完成 |
| 4 | P0 | F-IMG-05 | 标注 debounce 自动保存 | 完成 |
| 5 | P1 | F-COL-01 / F-ML-02 | 预标注失败 WS；retry API 测试 | 完成 |
| 6 | P1 | F-LLM-01 | 最小成对偏好 UI | 完成 |
| 7 | P0 | F-PRJ-02 | zip/多文件导入 | 完成 |
| 8 | P0 | F-ML-04 | 非图预标注路径 | 完成 |
| 9 | P1 | M4 | 最小 K8s | 完成 |
| 10 | P1 | F-COL-02 | 任务 soft lock | 完成 |

| 11 | P1 | F-PRJ-04 | COCO 导出含 segmentation | 完成 |
| 12 | P1 | F-PRJ-03 | Annotator Submit 按钮 | 完成 |
| 13 | P0 | M2 | Redis realtime bridge（worker→API WS） | 完成 |
| 14 | P1 | F-AUTH-03 | Audit 查询 API + Settings 页 | 完成 |
| 15 | P1 | F-PRJ-04 | COCO width/height from meta | 完成 |
| 16 | P1 | M1 | MinIO media_service unit mock | 完成 |
| 17 | P1 | F-AUTH-01 | logout API + ready Redis 检查 | 完成 |
| 18 | P1 | F-PRJ-04 | YOLO darknet txt 导出 | 完成 |

M0–M2 主干与常见尾巴已关。再往后主要是 M3 深化 / 真权重 / OT 等延后项。
