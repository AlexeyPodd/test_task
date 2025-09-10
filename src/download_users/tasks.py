import httpx
from celery.utils.log import get_task_logger

from src import config
from src.celery_worker import celery_worker
from src.download_users.file_writer import save_user_data_to_file

logger = get_task_logger(__name__)


@celery_worker.task
def download_users_data_task(save_path, api_url):
    logger.info(f"Starting to download users data from {api_url}.")

    with httpx.Client() as client:
        response = client.get(api_url)

    users_data = list(map(
        lambda ud: {k: v for k, v in ud.items() if k in config.DOWNLOADED_USERS_DATA_KEYS},
        response.json(),
    ))

    save_user_data_to_file(users_data, save_path)

    return f"Downloaded users were saved in {save_path} directory."
