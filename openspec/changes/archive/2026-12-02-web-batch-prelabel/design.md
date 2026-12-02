# Design: web-batch-prelabel

Extend `start(projectId, taskIdOrIds)` to normalize to `string[]`. ProjectDetail uses Ant Table `rowSelection` + model Select + button. Reuse store `loadModels` / `pollUntilDone` lightly (toast on start; optional poll). AnnotatorPage keeps passing a single id.
