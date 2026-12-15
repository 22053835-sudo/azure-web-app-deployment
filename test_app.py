import pytest
from app import create_app
@pytest.fixture
def client(tmp_path):
    return create_app({'TESTING':True,'DATABASE':str(tmp_path/'test.db')}).test_client()
def test_home(client):
    assert b'Local demonstration' in client.get('/').data
def test_health(client):
    assert client.get('/health').json == {'status':'ok','database':'sqlite'}
def test_create_and_list(client):
    assert client.post('/api/deployments',json={'name':'Demo','environment':'development'}).status_code == 201
    assert client.get('/api/deployments').json[0]['name']=='Demo'
def test_invalid_input(client):
    assert client.post('/api/deployments',json={'name':'','environment':'bad'}).status_code == 400
    assert client.post('/api/deployments',json=[]).status_code == 400
