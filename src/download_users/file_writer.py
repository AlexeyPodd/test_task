import csv
import os
from datetime import datetime

from src import config


def save_user_data_to_file(users_data, save_dir_absolute_path):
    # generating filename
    filename = f"{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.csv"
    save_path = os.path.abspath(os.path.join(save_dir_absolute_path, filename))

    try:
        # Generating file
        with open(save_path, 'w', newline='') as csvfile:
            writer = csv.DictWriter(
                csvfile,
                fieldnames=config.DOWNLOADED_USERS_DATA_KEYS,
            )
            writer.writeheader()

            for user_data in users_data:
                writer.writerow(user_data)
    except:
        # Deleting file from file system, if failed to write content in it
        if os.path.exists(save_path):
            os.remove(save_path)
