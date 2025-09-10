from celery import Celery

celery_worker = Celery(
    "keylabs_test_project",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)
celery_worker.autodiscover_tasks(['src.download_users.tasks'])