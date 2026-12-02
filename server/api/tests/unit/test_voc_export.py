import io
import zipfile

from app.services.voc_export import build_voc_document, build_voc_zip_bytes


def test_voc_bbox_xml_contains_bndbox() -> None:
    doc = build_voc_document(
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
    )
    assert len(doc["images"]) == 1
    xml = doc["images"][0]["xml"]
    assert "<name>car</name>" in xml
    assert "<xmin>10</xmin>" in xml
    assert "<ymin>5</ymin>" in xml
    assert "<xmax>30</xmax>" in xml
    assert "<ymax>15</ymax>" in xml


def test_build_voc_zip_bytes() -> None:
    doc = build_voc_document(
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
    )
    raw = build_voc_zip_bytes(doc)
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        assert "Annotations/a.xml" in zf.namelist()
        body = zf.read("Annotations/a.xml").decode()
        assert "<bndbox>" in body


def test_skip_without_dimensions() -> None:
    doc = build_voc_document(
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
    )
    assert doc["images"] == []
