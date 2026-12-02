# Design: web-segment-polygon

Reuse polygon drawing path. New tool `segmentation` behaves like polygon for input; completed shapes store `ann_type: "segmentation"` with `{ points: [[x,y],...] }` (same as polygon). Serializer treats segmentation as geometry. Distinct stroke color (e.g. green) optional for UX. ADR 0005 records polygon-approx vs pixel mask.
