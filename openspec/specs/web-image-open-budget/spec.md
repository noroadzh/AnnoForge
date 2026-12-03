# web-image-open-budget 规格

## 目的
TBD - 由归档变更 nfr01-image-open-bench 创建。归档后更新目的。

## 需求

### 需求: 图像解码路径具备可执行的打开预算
Web 客户端应为 image blob 解码为 bitmap 定义 3000ms 预算，并提供供自动化测试使用的可度量 helper。

#### 场景: 单元基准中解码在预算内完成
- **当** 在测试下通过度量 helper 解码合成 image blob
- **则** 耗时低于 3000ms