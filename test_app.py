import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c

def test_home(client):
    # This checks if the main page loads (Status 200)
    response = client.get('/')
    assert response.status_code == 200

def test_health(client):
    # This checks your health check endpoint
    response = client.get('/health')
    assert response.status_code == 200
