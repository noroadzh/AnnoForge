from celery import Celery

from app.core.settings import get_settings

settings = get_settings()

celery_app = Celery(
    "annoforge",
    broker=settings.celery_broker_url,
    include=["workers.tasks_prelabel"],
)
celery_app.conf.update(
    task_always_eager=settings.celery_eager,
    task_eager_propagates=True,
    task_ignore_result=True,
)
