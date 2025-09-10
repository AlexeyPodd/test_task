import uvicorn
from fastapi import FastAPI

from src.to_do_tasks.router import router as tasks_router
from src.download_users.router import router as user_downloads_router

tags_metadata = [
    {
        "name": "Tasks",
        "description": "Operations with tasks.",
    }
]

app = FastAPI(
    title="Task Manager API",
    version="1.0.0",
    openapi_tags=tags_metadata,
)

app.include_router(tasks_router)
app.include_router(user_downloads_router)


if __name__ == "__main__":
    uvicorn.run("src.main:app", host='0.0.0.0', reload=True)
