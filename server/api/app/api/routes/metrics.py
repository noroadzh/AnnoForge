from collections import Counter

from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from sqlalchemy import select

from app.db.models import PreLabelJob
from app.db.session import get_session_factory

router = APIRouter(tags=["metrics"])


def _escape_label(value: str) -> str:
    return value.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"')


async def _prelabel_status_counts() -> dict[str, int]:
    factory = get_session_factory()
    async with factory() as session:
        rows = (await session.execute(select(PreLabelJob.status))).scalars().all()
    return dict(Counter(str(s) for s in rows))


def render_metrics(status_counts: dict[str, int] | None) -> str:
    lines = [
        "# HELP annoforge_up 1 if the API process is up",
        "# TYPE annoforge_up gauge",
        "annoforge_up 1",
        "# HELP annoforge_prelabel_jobs Count of prelabel jobs by status",
        "# TYPE annoforge_prelabel_jobs gauge",
    ]
    if status_counts is not None:
        for status, count in sorted(status_counts.items()):
            label = _escape_label(status)
            lines.append(f'annoforge_prelabel_jobs{{status="{label}"}} {count}')
    lines.append("")
    return "\n".join(lines)


@router.get("/metrics")
async def metrics() -> PlainTextResponse:
    counts: dict[str, int] | None
    try:
        counts = await _prelabel_status_counts()
    except Exception:
        counts = None
    body = render_metrics(counts)
    return PlainTextResponse(content=body, media_type="text/plain; version=0.0.4; charset=utf-8")
