# 图像标注画布采用 Fabric.js

- 状态：Accepted
- 日期：2026-11-30

## 背景

需要框、多边形、分割相关交互与缩放平移；备选 Konva.js。

## 决策

前端画布使用 **Fabric.js**；状态管理用 Zustand；UI 用 Ant Design。

## 后果

- 利：栈统一，避免双画布库  
- 弊：若未来强依赖 Konva 生态需 ADR 改栈并评估迁移成本  
