import os

DOWNLOADED_USERS_SAVE_PATH = os.path.abspath(os.path.join(os.path.abspath(__file__), "..", "..", "saved_users"))
DOWNLOADED_USERS_API_URL = "https://jsonplaceholder.typicode.com/users"
DOWNLOADED_USERS_DATA_KEYS = ("id", "name", "email")