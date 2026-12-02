import pytest
from httpx import AsyncClient
from sqlalchemy import select

from app.db.models import PreLabelJob, Project, User
from app.db.session import get_session_factory


@pytest.mark.asyncio
async def test_metrics_exposes_up_gauge(client: AsyncClient) -> None:
    resp = await client.get("/metrics")
    assert resp.status_code == 200
    assert "text/plain" in resp.headers.get("content-type", "")
    body = resp.text
    assert "annoforge_up 1" in body
    assert "annoforge_prelabel_jobs" in body


@pytest.mark.asyncio
async def test_metrics_counts_prelabel_jobs(client: AsyncClient) -> None:
    factory = get_session_factory()
    async with factory() as session:
        user = User(
            email="metrics-seed@example.com",
            password_hash="x",
            display_name="M",
        )
        session.add(user)
        await session.flush()
        project = Project(name="MetricsSeed", description="", created_by=user.id)
        session.add(project)
        await session.flush()
        session.add(
            PreLabelJob(
                project_id=project.id,
                model="mock-detect",
                params_json={},
                task_ids=[],
                status="queued",
                progress=0,
                created_by=user.id,
            )
        )
        await session.commit()

    resp = await client.get("/metrics")
    assert resp.status_code == 200
    assert 'annoforge_prelabel_jobs{status="queued"}' in resp.text

    # sanity: seed row still present
    async with factory() as session:
        count = len((await session.execute(select(PreLabelJob))).scalars().all())
    assert count >= 1
