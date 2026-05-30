# tests/test_tasks.py
import json
from src.app import app

client = app.test_client()

def test_create_task():
    resp = client.post('/tasks', json={'title': 'Minha tarefa'})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data['title'] == 'Minha tarefa'