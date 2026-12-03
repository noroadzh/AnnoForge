# web-export-ui 规格

## 目的

允许项目成员从 Web UI 下载项目标注导出 JSON。

## 需求

### 需求: 成员可下载标注导出 JSON
Web 应用应提供控件，请求项目标注导出端点并将 JSON 文件下载到用户设备。

#### 场景: 下载导出
- **当** 项目成员在项目 settings 的 export 标签页点击 export
- **则** 浏览器下载包含导出 payload 的 JSON 文档

### 需求: 成员可下载 COCO 导出 JSON
Web 应用应在项目 settings 的 export 标签页提供控件，请求项目 COCO 导出端点并将 JSON 文件下载到用户设备。现有的 annotations JSON 下载控件应保持可用。

#### 场景: 下载 COCO 导出
- **当** 项目成员在项目 settings 的 export 标签页点击 COCO export 控件
- **则** 浏览器从 COCO 导出端点下载 JSON 文档