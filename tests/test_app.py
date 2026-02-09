import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
import app as app_module
from app import app

@pytest.fixture
def client():
    """Cria um cliente de teste Flask"""
    app.config['TESTING'] = True
    # Reset state between tests
    app_module.todos = []
    app_module.next_id = 1
    with app.test_client() as client:
        yield client

def test_health_check(client):
    """Testa o endpoint de health check"""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {'status': 'healthy'}

def test_get_todos_empty(client):
    """Testa GET /todos quando não há tarefas"""
    response = client.get('/todos')
    assert response.status_code == 200
    assert response.json == []

def test_create_todo(client):
    """Testa criação de nova tarefa"""
    response = client.post('/todos', json={'title': 'Test task'})
    assert response.status_code == 201
    assert response.json['title'] == 'Test task'
    assert response.json['completed'] == False

def test_create_todo_without_title(client):
    """Testa criação sem título (deve falhar)"""
    response = client.post('/todos', json={})
    assert response.status_code == 400
    assert 'error' in response.json

def test_update_todo(client):
    """Testa atualização de tarefa"""
    # Primeiro cria
    create_response = client.post('/todos', json={'title': 'Test'})
    todo_id = create_response.json['id']
    
    # Depois atualiza
    update_response = client.put(f'/todos/{todo_id}', json={'completed': True})
    assert update_response.status_code == 200
    assert update_response.json['completed'] == True

def test_delete_todo(client):
    """Testa deleção de tarefa"""
    # Cria
    create_response = client.post('/todos', json={'title': 'Test'})
    todo_id = create_response.json['id']
    
    # Deleta
    delete_response = client.delete(f'/todos/{todo_id}')
    assert delete_response.status_code == 204
    
    # Verifica que foi deletado
    get_response = client.get('/todos')
    assert len(get_response.json) == 0
