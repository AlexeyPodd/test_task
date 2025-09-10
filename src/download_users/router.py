from fastapi import APIRouter, HTTPException

from src import config
from src.download_users.tasks import download_users_data_task

router = APIRouter(prefix="/get_users", tags=["Users Downloads"])


@router.post("/", summary="Start downloading users data")
def download_users_data():
    try:
        download_users_data_task.delay(
            save_path=config.DOWNLOADED_USERS_SAVE_PATH,
            api_url=config.DOWNLOADED_USERS_API_URL,
        )
        return "Download process started"
    except:
        raise HTTPException(400, detail="Failed to download users data")
