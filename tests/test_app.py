
from fastapi.testclient import TestClient  #should be in test.app.py or conftest.py?

from app.main import app


def test_read_root():
    client = TestClient(app)

    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}