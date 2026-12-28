
from fastapi.testclient import TestClient  #should be in test.app.py or conftest.py?

from app.main import app

client = TestClient(app)
    

def test_create_user(client):
    user_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpassword"
    }

    response = client.post("/register", json=user_data)
    data = response.json()

    assert response.status_code == 201
    assert data["username"] == "testuser"
    assert data["email"] == "testuser@example.com"
    assert "password" not in data  # Ensure password is not returned in the response

def test_list_users(client):
    response = client.get("/users/")
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data["users"], list)