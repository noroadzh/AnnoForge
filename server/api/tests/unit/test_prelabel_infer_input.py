import base64
from unittest.mock import patch

import pytest

from app.services.prelabel_infer_input import (
    build_infer_input,
    extract_frame_at,
    extract_poster_frame,
    resolve_video_frame_times,
    stamp_payload_t,
)


def test_text_modality_uses_meta_without_media() -> None:
    inp = build_infer_input(
        task_id="t1",
        modality="text",
        media_key="",
        meta={"text": "hello"},
        media_bytes=None,
    )
    assert inp["modality"] == "text"
    assert inp["extra"]["text"] == "hello"
    assert "image_b64" not in inp["extra"]


def test_llm_preference_copies_pair_meta() -> None:
    inp = build_infer_input(
        task_id="t1",
        modality="llm_preference",
        media_key="",
        meta={"prompt": "Q", "response_a": "A", "response_b": "B"},
        media_bytes=None,
    )
    assert inp["extra"]["prompt"] == "Q"
    assert inp["extra"]["response_a"] == "A"


def test_image_requires_bytes() -> None:
    with pytest.raises(ValueError, match="media required"):
        build_infer_input(
            task_id="t1",
            modality="image",
            media_key="a.jpg",
            meta={},
            media_bytes=None,
        )
    raw = b"abc"
    inp = build_infer_input(
        task_id="t1",
        modality="image",
        media_key="a.jpg",
        meta={},
        media_bytes=raw,
    )
    assert inp["extra"]["image_b64"] == base64.b64encode(raw).decode("ascii")


def test_video_jpeg_passthrough_as_image() -> None:
    jpeg = b"\xff\xd8\xff" + b"\x00" * 32
    inp = build_infer_input(
        task_id="t1",
        modality="video",
        media_key="clip.mp4",
        meta={},
        media_bytes=jpeg,
    )
    assert inp["modality"] == "image"
    assert inp["extra"]["source_modality"] == "video"
    assert inp["extra"]["image_b64"] == base64.b64encode(jpeg).decode("ascii")


def test_audio_rejected() -> None:
    with pytest.raises(ValueError, match="audio modality"):
        build_infer_input(
            task_id="t1",
            modality="audio",
            media_key="a.wav",
            meta={},
            media_bytes=b"RIFF",
        )


def test_extract_poster_uses_ffmpeg_when_not_image() -> None:
    fake = b"not-an-image-container"
    with patch("app.services.prelabel_infer_input.shutil.which", return_value="/bin/ffmpeg"):
        with patch("app.services.prelabel_infer_input.subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = b"\xff\xd8\xff\x00frame"
            run.return_value.stderr = b""
            out = extract_poster_frame(fake)
    assert out.startswith(b"\xff\xd8\xff")


def test_extract_poster_errors_without_ffmpeg() -> None:
    with patch("app.services.prelabel_infer_input.shutil.which", return_value=None):
        with pytest.raises(ValueError, match="ffmpeg"):
            extract_poster_frame(b"not-an-image")


def test_extract_frame_at_passes_seek_to_ffmpeg() -> None:
    fake = b"not-an-image-container"
    with patch("app.services.prelabel_infer_input.shutil.which", return_value="/bin/ffmpeg"):
        with patch("app.services.prelabel_infer_input.subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = b"\xff\xd8\xff\x00seek"
            run.return_value.stderr = b""
            out = extract_frame_at(fake, 1.5)
    assert out.startswith(b"\xff\xd8\xff")
    cmd = run.call_args.args[0]
    assert "-ss" in cmd
    assert "1.5" in cmd


def test_build_infer_input_video_uses_frame_time() -> None:
    fake = b"not-an-image-container"
    with patch(
        "app.services.prelabel_infer_input.extract_frame_at",
        return_value=b"\xff\xd8\xff\x00",
    ) as extract:
        inp = build_infer_input(
            task_id="t1",
            modality="video",
            media_key="clip.mp4",
            meta={},
            media_bytes=fake,
            frame_time=2.25,
        )
    extract.assert_called_once_with(fake, 2.25)
    assert inp["extra"]["source_modality"] == "video"
    assert inp["extra"]["frame_time"] == 2.25


def test_stamp_payload_t_sets_seconds() -> None:
    assert stamp_payload_t({"x": 1}, 3.5) == {"x": 1, "t": 3.5}


def test_resolve_times_prefers_explicit_list() -> None:
    assert resolve_video_frame_times(
        {"times": [1.0, 2.0], "interval_sec": 5}
    ) == [1.0, 2.0]


def test_resolve_uniform_sample_interval() -> None:
    assert resolve_video_frame_times(
        {"interval_sec": 2, "max_frames": 3, "t_start": 0}
    ) == [0.0, 2.0, 4.0]


def test_resolve_respects_t_end_and_cap() -> None:
    assert resolve_video_frame_times(
        {"interval_sec": 1, "max_frames": 50, "t_start": 0, "t_end": 2.5}
    ) == [0.0, 1.0, 2.0]


def test_resolve_none_without_times_or_interval() -> None:
    assert resolve_video_frame_times({}) is None
    assert resolve_video_frame_times(None) is None
