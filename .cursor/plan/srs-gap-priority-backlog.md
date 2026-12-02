# SRS 缺口优先级 backlog

> 对照：`docs/02-需求与设计/需求规格说明.md`  
> 更新：2026-12-02（诚实复审：切片交付 ≠ SRS 全文验收）

## 跳过 / 延后（明确不做）

| ID | 说明 |
|----|------|
| F-COL-02 OT | 仅 soft lock + 乐观版本；**不做 OT** |
| F-IMG-02 像素掩膜 | 已用多边形近似（ADR 0005） |
| F-ML-04 真 LLM 权重 | stub 契约保留；真权重延后 |

## 仍未完成（相对 SRS 原文）

### P0

| ID | 状态 | 缺口 |
|----|------|------|
| F-PRJ-01 | PARTIAL | 有创建/归档/标签；**无项目级「标注类型」配置**（modality 只在建任务时选） |
| F-PRJ-03 | DONE | 筛选 + Submit + **admin Accept/Reject（含批量）**；API 审核态需 admin |
| F-ML-04 | PARTIAL | 适配器+默认 stub 有；**生产路径依赖 YOLO/SAM 权重；LLM 仅 stub** |

### P1

| ID | 状态 | 缺口 |
|----|------|------|
| F-AUTH-03 | PARTIAL | 导出/归档审计+查询有；**无删除项目及对应审计**（SRS 写「删除项目」） |
| F-PRJ-04 | PARTIAL | JSON/COCO/YOLO-JSON 有；**YOLO 非按图 `.txt` 包；无 VOC 等** |
| F-VID-01 | PARTIAL | 时间轴+当前帧几何有；**无视频区间/片段标注** |
| F-LLM-01 | PARTIAL | 成对 A/B/Tie 有；**无排序/ranking** |
| F-COL-01 | DONE | prelabel/annotation WS + **`task.updated` status 广播** |

### P2

| ID | 状态 | 缺口 |
|----|------|------|
| F-COL-02 | PARTIAL→延后 OT | Soft lock **已交付**；相对 SRS「锁或 OT」只覆盖锁一侧 |

### NFR（SRS 未标 Pri，仍有缺口）

| ID | 缺口 |
|----|------|
| NFR-01 | 无 <3s 打开可标注的基准/CI |
| NFR-03 | 有 health/ready/k8s 清单；无扩缩容运行验证 |
| NFR-06 | 任务可追踪；无集中日志/指标栈 |

## 已基本达标（相对当前默认方案）

F-AUTH-01/02，F-PRJ-02，F-IMG-01/02(近似)/03/04/05，F-TXT-01，F-AUD-01(最小)，F-ML-01/02/03/05，F-UX-01，及上表「切片完成」历史行（Web 门禁、zip、debounce、soft lock、audit 读、COCO dims、YOLO-JSON、logout/ready Redis 等）。

## 建议下一切片顺序

1. ~~F-PRJ-03 / F-COL-01~~（本轮完成）  
2. **F-ML-04** — 文档化 real YOLO/SAM 开关 + UI 展示 `mode`  
3. **F-PRJ-04** — YOLO zip（每图 `.txt` + `classes.txt`）  
4. **F-VID-01** — `video_span` 区间标注  
5. **F-PRJ-01** — 项目级标注类型配置  

口令：`继续` 默认从 **F-ML-04** 开做。
