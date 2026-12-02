# Design: coco-export-segmentation

Map `ann_type in {"polygon","segmentation"}` through `_polygon_from_payload`. Same COCO fields as polygon. Invalid/short rings still skipped.
