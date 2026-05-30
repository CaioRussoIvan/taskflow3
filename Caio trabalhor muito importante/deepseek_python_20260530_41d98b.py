import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from app import app

client = app.test_client()


def test_create_task_success():
    resp = client.post('/tasks', json={
        'title': 'Comprar material',
        'priority': 'Alta',
        'responsible': 'Caio'
    })
    assert resp.status_code == 201
    data = resp.get_json()
    assert data['title'] == 'Comprar material'
    assert data['priority'] == 'Alta'
    assert data['responsible'] == 'Caio'
    assert data['status'] == 'A Fazer'


def test_create_task_without_title():
    resp = client.post('/tasks', json={'priority': 'Baixa'})
    assert resp.status_code == 400
    assert 'title' in resp.get_json()['error']


def test_list_tasks():
    resp = client.get('/tasks')
    assert resp.status_code == 200
    tasks = resp.get_json()
    assert isinstance(tasks, list)


def test_get_task_by_id_found():
    client.post('/tasks', json={'title': 'Tarefa única'})
    resp = client.get('/tasks/1')
    assert resp.status_code == 200
    assert resp.get_json()['id'] == 1


def test_get_task_by_id_not_found():
    resp = client.get('/tasks/999')
    assert resp.status_code == 404


def test_update_task():
    client.post('/tasks', json={'title': 'Antiga'})
    resp = client.put('/tasks/1', json={'status': 'Concluído'})
    assert resp.status_code == 200
    assert resp.get_json()['status'] == 'Concluído'


def test_update_invalid_status():
    client.post('/tasks', json={'title': 'Inválido'})
    resp = client.put('/tasks/1', json={'status': 'Atrasado'})
    assert resp.status_code == 400


def test_delete_task():
    client.post('/tasks', json={'title': 'Para deletar'})
    resp = client.delete('/tasks/1')
    assert resp.status_code == 200
    # Verifica se foi removida
    list_resp = client.get('/tasks')
    assert len(list_resp.get_json()) == 0


def test_filter_by_priority():
    client.post('/tasks', json={'title': 'Alta', 'priority': 'Alta'})
    client.post('/tasks', json={'title': 'Baixa', 'priority': 'Baixa'})
    resp = client.get('/tasks?priority=Alta')
    tasks = resp.get_json()
    assert len(tasks) == 1
    assert tasks[0]['priority'] == 'Alta'


def test_filter_by_responsible():
    client.post('/tasks', json={'title': 'Tarefa A', 'responsible': 'João'})
    client.post('/tasks', json={'title': 'Tarefa B', 'responsible': 'Maria'})
    resp = client.get('/tasks?responsible=João')
    tasks = resp.get_json()
    assert len(tasks) == 1
    assert tasks[0]['responsible'] == 'João'