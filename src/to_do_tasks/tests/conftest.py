import copy
from datetime import datetime

import pytest


@pytest.fixture
def fake_tasks():
    fake = {
        1: {
            "id": 1,
            "name": "name1",
            "task_description": "task_description1",
            "deadline": datetime(2026, 1, 1),
            "completed": False,
            "priority": "medium",
            "created_at": datetime(2025, 1, 1),
            "updated_at": datetime(2025, 2, 2),
        },
        2: {
            "id": 2,
            "name": "name2",
            "task_description": "task_description2",
            "deadline": datetime(2027, 1, 1),
            "completed": False,
            "priority": "medium",
            "created_at": datetime(2025, 10, 10),
            "updated_at": datetime(2025, 10, 20),
        },
    }
    return copy.deepcopy(fake)

@pytest.fixture
def fake_tasks_with_isoformated_dates(fake_tasks):
    for task_id in fake_tasks:
        for field_name in ["created_at", "updated_at", 'deadline']:
            fake_tasks[task_id][field_name] = fake_tasks[task_id][field_name].isoformat()
    return fake_tasks
