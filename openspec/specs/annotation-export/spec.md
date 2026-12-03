# annotation-export 规格

## 目的

允许项目成员以可移植 JSON 文档导出全部任务标注，供下游使用。

## 需求

### 需求：成员可将项目标注导出为 JSON
系统应提供 export 端点，返回可访问项目的任务及其标注。

#### 场景：导出包含任务标注
- **当** 成员为含已标注任务的项目请求标注导出
- **则** 响应 JSON 包含这些任务及标注项

### 需求：成员可将项目标注导出为 COCO JSON
系统应为可访问项目提供 COCO export 端点，返回包含 `info`、`licenses`、`images`、`categories`、`annotations` 的 JSON 文档。访问应要求对项目至少具备 viewer 角色（与现有 annotation JSON export 相同）。

#### 场景：COCO 导出包含 bbox 与 polygon
- **当** 成员为含有带 bbox 和/或 polygon 标注的 image 任务的项目请求 COCO export
- **则** 响应在 `images` 下包含这些 image 任务，在 `categories` 下包含映射的类别，以及对应的 COCO annotation 对象，含 `bbox` 与（对 polygon）`segmentation`

#### 场景：COCO 导出包含 segmentation ann_type
- **当** 成员为带有 `ann_type` segmentation 且 points 有效的 image 任务请求 COCO export
- **则** 这些标注出现在 COCO `annotations` 中，带 polygon 风格的 `segmentation` rings

#### 场景：空项目仍返回有效 COCO 文档
- **当** 成员为无 image 任务或无不可导出几何的项目请求 COCO export
- **则** 响应为有效 COCO 文档，按情况 `images` 和/或 `annotations` 数组为空

#### 场景：省略非 image 任务
- **当** 项目包含非 image 模态任务
- **则** 这些任务不出现在 COCO `images` 列表中

### 需求：COCO categories 从 label schema 或 label id 解析
COCO export 应在存在时从项目 label schema 的 `labels` 构建 `categories`（以各 label 的 `id` 作为类别 name 来源，`name` 可用时使用）。无 schema labels 时，export 应从所含标注上的 distinct annotation `label_id` 值推导 categories。

#### 场景：categories 来自 label schema
- **当** 项目有带 labels 的 label schema，且标注使用这些 label id
- **则** 每个 schema label 作为 COCO category 出现

#### 场景：schema 为空时 categories 来自 annotation label id
- **当** 项目无 label schema labels 但标注有 `label_id` 值
- **则** distinct `label_id` 值作为 COCO categories 出现

### 需求：COCO bbox 几何映射
COCO export 应将 payload 为 `{x,y,w,h}` 的 `bbox` 标注映射为 COCO `bbox` `[x,y,w,h]`，空 `segmentation`，`area` 等于 `w*h`。

#### 场景：bbox 映射为 COCO bbox
- **当** image 任务有 payload 为 `{x,y,w,h}` 的 bbox 标注
- **则** COCO annotation 具有 `bbox` `[x,y,w,h]`、空 `segmentation`，`area` 为 `w*h`

### 需求：COCO polygon 几何映射
COCO export 应将至少三个 `[x,y]` 点的 `polygon` 与 `segmentation` 标注映射为 flat `segmentation` ring，以及派生的轴对齐 `bbox`，其 `area` 为宽乘高。`segmentation` ann_type 与 polygon 使用相同的 points payload（polygon 近似）。

#### 场景：polygon 映射为 segmentation 与外接 bbox
- **当** image 任务有至少三点的 polygon 标注
- **则** COCO annotation 具有 flat `segmentation` ring、派生 `bbox` 及匹配 `area`

#### 场景：segmentation ann_type 与 polygon 同样映射
- **当** image 任务有至少三点的 segmentation 标注
- **则** COCO annotation 按与 polygon 相同的映射纳入

### 需求：COCO export 跳过无效几何且不失败
COCO export 应跳过缺少必需几何字段、polygon 点少于三个或使用不受支持 `ann_type` 的标注，且 export 仍成功。不论 `source` 或 `status`，均应纳入有效标注。image 的 `width` 与 `height` 应在 task `meta_json` 存在正值时使用；否则可为 `0`。

#### 场景：跳过无效几何
- **当** 标注缺少必需几何字段或 polygon 点少于三个
- **则** 该标注从 COCO `annotations` 中省略，且 export 仍成功

#### 场景：有 meta 尺寸时 COCO 使用之
- **当** image 任务在 meta_json 中有正 width 与 height
- **则** COCO image 条目使用这些尺寸

### 需求：成员可将项目标注导出为 YOLO 标签
系统应为可访问项目提供 YOLO 导向 export，在 task meta 中已知 image width/height 时，将 image bbox 标注映射为归一化 class-index 行。访问应要求至少 viewer 角色。

#### 场景：bbox 映射为 YOLO 行
- **当** image 任务有 meta width/height 及 bbox 标注
- **则** export 在该 image 条目下包含该标注的归一化 YOLO 行

#### 场景：缺少尺寸则跳过几何
- **当** image 任务缺少正 width/height
- **则** 该任务从 YOLO image 条目中省略

### 需求：成员可将 YOLO 标签下载为 zip
系统应提供 zip export，包含 `classes.txt` 及每张已知尺寸且含 bbox 标注的 image 任务对应的 YOLO label `.txt` 文件。

#### 场景：zip 包含 classes 与 label 文件
- **当** 成员为含已 sizing 的 image bbox 的项目下载 YOLO zip
- **则** 归档包含 classes.txt 及至少一个带归一化行的 labels/*.txt

### 需求：成员可导出 VOC 标注 zip
在已知 image 尺寸时，系统应为 image bbox 标注提供 Pascal VOC XML zip。

#### 场景：zip 包含带尺寸 bbox image 的 XML
- **当** 成员为含已 sizing 的 image bbox 的项目下载 VOC zip
- **则** 归档包含带 object bndbox 元素的 Annotations/*.xml

### 需求：成员可将 LLM 偏好标注导出为 JSON
系统应为项目提供 preference_pair 与 preference_rank 标注的 JSON export。

#### 场景：导出包含 pair 选择
- **当** 成员为含人工 preference_pair 的项目下载 preferences JSON
- **则** 响应在 items 下包含该 pair 及 chosen value