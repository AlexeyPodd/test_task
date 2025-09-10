from datetime import datetime

from fastapi.testclient import TestClient
from src.main import app
from unittest.mock import patch


client = TestClient(app)

class TestAPIGet:
    def test_get_empty_tasks(self):
        response = client.get('/tasks/')
        assert response.status_code == 200
        assert response.json() == []


    def test_get_mocked_tasks(self, fake_tasks, fake_tasks_with_isoformated_dates):
        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response = client.get('/tasks/')
            assert response.status_code == 200
            assert response.json() == list(fake_tasks_with_isoformated_dates.values())


class TestAPIPost:
    def test_post_creates_task(self):
        json = {
            "name": "name1",
            "task_description": "task_description1",
            "deadline": datetime(2026, 1, 1).isoformat(),
            "priority": "medium",
        }

        fake_tasks = {}
        fake_next_id = 1
        with patch('src.to_do_tasks.router.tasks', fake_tasks), patch('src.to_do_tasks.router.next_id', fake_next_id):
            response = client.post('/tasks/', json=json)

        assert response.status_code == 200
        assert response.status_code == 200
        assert response.status_code == 200

        response_json = response.json()
        assert response_json.pop('created_at')
        assert response_json.pop('updated_at')
        assert response_json.pop('id') == 1
        assert response_json.pop('completed') == False

        assert response_json == json

        assert len(fake_tasks) == 1


    def test_post_not_creating_task_without_name(self):
        json = {
            "task_description": "task_description1",
            "deadline": datetime(2026, 1, 1).isoformat(),
            "priority": "medium",
        }
        fake_tasks = {}
        fake_next_id = 1
        with patch('src.to_do_tasks.router.tasks', fake_tasks), patch('src.to_do_tasks.router.next_id', fake_next_id):
            response = client.post('/tasks/', json=json)

        assert response.status_code == 422
        assert len(fake_tasks) == 0


    def test_post_multiple_creations(self):
        json = {
            "name": "name1",
            "task_description": "task_description1",
            "deadline": datetime(2026, 1, 1).isoformat(),
            "priority": "medium",
        }
        fake_tasks = {}
        fake_next_id = 1
        with patch('src.to_do_tasks.router.tasks', fake_tasks), patch('src.to_do_tasks.router.next_id', fake_next_id):
            response = client.post('/tasks/', json=json)
            response = client.post('/tasks/', json=json)
            response = client.post('/tasks/', json=json)

        assert len(fake_tasks) == 3
        assert fake_tasks[1] and fake_tasks[2] and fake_tasks[3]


class TestAPIPut:
    def test_put_changes_task_name(self, fake_tasks, fake_tasks_with_isoformated_dates):
        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response = client.put('/tasks/1/', json={"name": 'changed name'})

        assert response.status_code == 200

        response_json = response.json()
        assert response_json['name'] == 'changed name'
        assert fake_tasks[1]['name'] == 'changed name'

    def test_put_change_try_of_not_existing_task_returns_404(self):
        fake_tasks = {}
        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response = client.put('/tasks/1/', json={"name": 'changed name'})

        assert response.status_code == 404

    def test_put_changes_update_time(self, fake_tasks):
        updated_at_before = fake_tasks[1]['updated_at'].isoformat()

        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response = client.put('/tasks/1/', json={"name": 'changed name'})

        assert response.json()['updated_at'] != updated_at_before



class TestAPIDelete:
    def test_delete_tasks(self, fake_tasks, fake_tasks_with_isoformated_dates):
        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response1 = client.delete('/tasks/1/')

        assert response1.status_code == 200
        assert len(fake_tasks) == 1

        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response2 = client.delete('/tasks/2/')

        assert response2.status_code == 200
        assert len(fake_tasks) == 0

    def test_delete_not_existing_task_returns_404(self):
        fake_tasks = {}
        with patch('src.to_do_tasks.router.tasks', fake_tasks):
            response1 = client.delete('/tasks/1/')

        assert response1.status_code == 404
