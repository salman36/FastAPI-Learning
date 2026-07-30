from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


# Test home api

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World! Welcome to FastAPI."}

# Test Add two numbers api

def test_add_numbers():
    response = client.get("/add?a=5&b=10")
    assert response.status_code == 200
    assert response.json() == {"result": 15}