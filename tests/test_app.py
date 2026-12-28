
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


def test_delete_user(client):
    # First, create a user to delete
    user_data = {
        "username": "deleteuser",
        "email": "deleteuser@example.com",
        "password": "deletepassword"
    }

    response = client.post("/register", json=user_data)
    user_id = response.json()["id"]

    # Then, delete the user
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204