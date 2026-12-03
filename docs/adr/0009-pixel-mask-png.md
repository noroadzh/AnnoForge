# 分割支持 PNG 像素掩膜类型

- 状态：Accepted（修订 0005）
- 日期：2026-12-03
- 取代：部分取代 [0005](./0005-segmentation-polygon-approx.md)（多边形仍保留）

## 背景

可选增强 O6：需要像素级掩膜而不只是多边形近似。

## 决策

新增 `ann_type: mask`，payload：`{ width, height, png_b64 }`。多边形 `segmentation` 仍可用。Web 提供 PNG 上传入口。

## 后果

- 利：可表达像素级区域  
- 弊：存储更大；导出格式需后续扩展  
