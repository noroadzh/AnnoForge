from app.services.yolo_export import build_yolo_document


def test_bbox_normalized_line() -> None:
    doc = build_yolo_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "a.jpg",
                "meta_json": {"width": 100, "height": 50},
                "annotations": [
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 10, "y": 5, "w": 20, "h": 10},
                    }
                ],
            }
        ],
        labels=[{"id": "car", "name": "Car"}],
    )
    assert doc["classes"] == ["car"]
    assert len(doc["images"]) == 1
    # cx=20/100=0.2, cy=10/50=0.2, w=0.2, h=0.2
    assert doc["images"][0]["lines"] == ["0 0.200000 0.200000 0.200000 0.200000"]


def test_build_yolo_zip_bytes() -> None:
    from app.services.yolo_export import build_yolo_zip_bytes
    import zipfile
    import io

    doc = build_yolo_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "folder/a.jpg",
                "meta_json": {"width": 100, "height": 50},
                "annotations": [
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 10, "y": 5, "w": 20, "h": 10},
                    }
                ],
            }
        ],
        labels=[{"id": "car", "name": "Car"}],
    )
    raw = build_yolo_zip_bytes(doc)
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        assert "classes.txt" in zf.namelist()
        assert "labels/a.txt" in zf.namelist()
        assert zf.read("classes.txt").decode() == "car\n"
        assert "0 0.200000" in zf.read("labels/a.txt").decode()


def test_skip_without_dimensions() -> None:
    doc = build_yolo_document(
        project_id="p1",
        tasks=[
            {
                "modality": "image",
                "media_key": "b.jpg",
                "meta_json": {},
                "annotations": [
                    {
                        "label_id": "car",
                        "ann_type": "bbox",
                        "payload": {"x": 1, "y": 1, "w": 2, "h": 2},
                    }
                ],
            }
        ],
        labels=None,
    )
    assert doc["images"] == []
