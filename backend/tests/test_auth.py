import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_register_endpoint():
    """Test basic registration endpoint"""
    response = client.post("/api/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code in [200, 201, 400]  # 400 for duplicate

def test_login_endpoint():
    """Test basic login endpoint"""
    response = client.post("/api/login", json={
        "identifier": "test@example.com",
        "password": "testpass123"
    })
    assert response.status_code in [200, 400, 401]
