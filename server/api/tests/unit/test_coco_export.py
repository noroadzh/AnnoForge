from app.services.coco_export import build_coco_document


def test_segmentation_ann_type_maps_like_polygon() -> None:
    doc = build_coco_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "seg.jpg",
                "annotations": [
                    {
                        "label_id": "person",
                        "ann_type": "segmentation",
                        "payload": {"points": [[0, 0], [4, 0], [4, 3]]},
                    }
                ],
            }
        ],
        labels=[{"id": "person", "name": "Person"}],
    )
    assert len(doc["annotations"]) == 1
    ann = doc["annotations"][0]
    assert ann["segmentation"] == [[0, 0, 4, 0, 4, 3]]
    assert ann["bbox"] == [0, 0, 4, 3]
    assert ann["area"] == 12
    assert ann["category_id"] == 1


def test_bbox_and_polygon_mapping() -> None:
    doc = build_coco_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "a.jpg",
                "annotations": [
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    },
                    {
                        "label_id": "car",
                        "ann_type": "polygon",
                        "payload": {"points": [[0, 0], [10, 0], [10, 5]]},
                    },
                ],
            }
        ],
        labels=[{"id": "car", "name": "Car"}],
    )
    assert doc["images"] == [
        {"id": 1, "file_name": "a.jpg", "width": 0, "height": 0},
    ]
    assert doc["categories"] == [{"id": 1, "name": "Car", "supercategory": ""}]
    assert len(doc["annotations"]) == 2
    bbox_ann = doc["annotations"][0]
    assert bbox_ann["bbox"] == [1, 2, 3, 4]
    assert bbox_ann["segmentation"] == []
    assert bbox_ann["area"] == 12
    assert bbox_ann["category_id"] == 1
    assert bbox_ann["image_id"] == 1
    poly_ann = doc["annotations"][1]
    assert poly_ann["segmentation"] == [[0, 0, 10, 0, 10, 5]]
    assert poly_ann["bbox"] == [0, 0, 10, 5]
    assert poly_ann["area"] == 50


def test_categories_from_label_ids_when_no_schema() -> None:
    doc = build_coco_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "b.jpg",
                "annotations": [
                    {
                        "label_id": "dog",
                        "ann_type": "bbox",
                        "payload": {"x": 0, "y": 0, "w": 1, "h": 1},
                    }
                ],
            }
        ],
        labels=None,
    )
    assert doc["categories"] == [{"id": 1, "name": "dog", "supercategory": ""}]


def test_skip_invalid_and_non_image() -> None:
    doc = build_coco_document(
        project_id="p1",
        tasks=[
            {
                "modality": "text",
                "media_key": "note.txt",
                "annotations": [
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    }
                ],
            },
            {
                "modality": "image",
                "media_key": "c.jpg",
                "annotations": [
                    {"label_id": "car", "ann_type": "bbox", "payload": {}},
                    {
                        "label_id": "car",
                        "ann_type": "polygon",
                        "payload": {"points": [[0, 0], [1, 1]]},
                    },
                    {"label_id": "car", "ann_type": "mask", "payload": {}},
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 1, "y": 2, "w": 3, "h": 4},
                    },
                ],
            },
        ],
        labels=[{"id": "car", "name": "Car"}],
    )
    assert len(doc["images"]) == 1
    assert doc["images"][0]["file_name"] == "c.jpg"
    assert len(doc["annotations"]) == 1
    assert doc["annotations"][0]["bbox"] == [1, 2, 3, 4]


def test_coco_uses_meta_dimensions() -> None:
    doc = build_coco_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "sized.jpg",
                "meta_json": {"width": 640, "height": 480},
                "annotations": [],
            }
        ],
        labels=[],
    )
    assert doc["images"][0]["width"] == 640
    assert doc["images"][0]["height"] == 480


def test_empty_project() -> None:
    doc = build_coco_document(project_id="p1", tasks=[], labels=[])
    assert doc["images"] == []
    assert doc["annotations"] == []
    assert doc["categories"] == []
    assert "info" in doc
    assert doc["licenses"] == []
