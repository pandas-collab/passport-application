import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import app
from backend.db.models import Base, User
from backend.core.security import get_password_hash

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[app.state.get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

def test_register_success(client):
    response = client.post("/api/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword123"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_register_duplicate_username(client):
    # First registration
    client.post("/api/register", json={
        "username": "testuser",
        "email": "test1@example.com",
        "password": "testpassword123"
    })
    
    # Second registration with same username
    response = client.post("/api/register", json={
        "username": "testuser",
        "email": "test2@example.com",
        "password": "testpassword123"
    })
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]

def test_register_duplicate_email(client):
    # First registration
    client.post("/api/register", json={
        "username": "testuser1",
        "email": "test@example.com",
        "password": "testpassword123"
    })
    
    # Second registration with same email
    response = client.post("/api/register", json={
        "username": "testuser2",
        "email": "test@example.com",
        "password": "testpassword123"
    })
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]

def test_register_validation_error(client):
    response = client.post("/api/register", json={
        "username": "ab",  # Too short
        "email": "invalid-email",
        "password": "123"  # Too short
    })
    assert response.status_code == 422
