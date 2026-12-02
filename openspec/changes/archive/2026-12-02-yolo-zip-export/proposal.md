# Proposal: yolo-zip-export
## Why
F-PRJ-04 YOLO JSON is awkward for training; need darknet-style zip.
## What Changes
`GET …/export/yolo.zip` → zip with `classes.txt` + `labels/<stem>.txt`; audit `export.yolo_zip`; Settings download.
## Non-Goals
Images inside zip; VOC.
