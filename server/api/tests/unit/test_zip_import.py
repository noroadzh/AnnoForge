from app.services.zip_import import extract_media_members, modality_for_name, should_skip_member
import io
import zipfile


def _zip(members: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name, data in members.items():
            zf.writestr(name, data)
    return buf.getvalue()


def test_modality_for_name() -> None:
    assert modality_for_name("a.JPG") == "image"
    assert modality_for_name("x.mp4") == "video"
    assert modality_for_name("clip.wav") == "audio"
    assert modality_for_name("x.txt") is None


def test_should_skip_macos() -> None:
    assert should_skip_member("__MACOSX/._a.jpg")
    assert should_skip_member(".hidden.png")
    assert not should_skip_member("folder/a.png")


def test_extract_skips_unsupported() -> None:
    members, skipped = extract_media_members(
        _zip({"a.png": b"1", "b.txt": b"2", "__MACOSX/._a.png": b"3"})
    )
    assert len(members) == 1
    assert members[0].filename == "a.png"
    assert any("b.txt" in s for s in skipped)
