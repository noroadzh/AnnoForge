# 分割支持 PNG 像素掩膜类型

- 状态：Accepted（修订 0005；**1.0 含画布画刷**）
- 日期：2026-12-03
- 取代：部分取代 [0005](./0005-segmentation-polygon-approx.md)（多边形仍保留）

## 背景

需要像素级掩膜，不单靠多边形近似。

## 决策

新增 `ann_type: mask`，payload：`{ width, height, png_b64 }`。Web 图像标注提供 **掩膜画刷**（可调笔宽）与 PNG 文件上传；多边形 `segmentation` 仍可用。

## 后果

- 利：可表达像素级区域，标注员可直接绘制  
- 弊：存储更大；导出格式扩展另案
