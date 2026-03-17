import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from passlib.context import CryptContext

from fastapi import FastAPI
from backend.api.auth import login_router
from backend.db.models import User, Base

# Test database setup
DATABASE_URL = "sqlite+aiosqlite:///:memory:"
test_engine = create_async_engine(DATABASE_URL, echo=True)
TestSessionLocal = async_sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Password hasher for tests
pwd_context = CryptContext(schemes=["bcrypt"])

# Create test app
@pytest.fixture
async def app():
    """
    Create a minimal FastAPI app for auth testing.
    """
    from fastapi import FastAPI
    app = FastAPI()
    app.include_router(login_router)
    return app

@pytest.fixture
async def client(app):
    """
    Async test client with in-memory database.
    """
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
    
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture
async def db():
    """
    Database session for test data setup.
    """
    async with TestSessionLocal() as session:
        yield session

async def create_test_user(db: AsyncSession, username: str, email: str, password: str):
    """Helper to create a test user."""
    user = User(
        username=username,
        email=email,
        password_hash=pwd_context.hash(password)
    )
    db.add(user)
    await db.commit()
    return user

@pytest.mark.asyncio
async def test_login_success_username(client, db):
    """Test successful login with username."""
    await create_test_user(db, "testuser", "test@example.com", "testpass123")
    
    response = await client.post("/login", data={
        "username": "testuser",
        "password": "testpass123"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["username"] == "testuser"
    assert isinstance(data["id"], int)

@pytest.mark.asyncio
async def test_login_success_email(client, db):
    """Test successful login with email."""
    await create_test_user(db, "testuser", "test@example.com", "testpass123")
    
    response = await client.post("/login", data={
        "username": "test@example.com",
        "password": "testpass123"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"

@pytest.mark.asyncio
async def test_login_wrong_password_returns_400(client, db):
    """Test login with wrong password returns 400."""
    await create_test_user(db, "testuser", "test@example.com", "testpass123")
    
    response = await client.post("/login", data={
        "username": "testuser",
        "password": "wrongpass"
    })
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid credentials"

@pytest.mark.asyncio
async def test_login_nonexistent_user_returns_400(client):
    """Test login with non-existent user returns 400."""
    response = await client.post("/login", data={
        "username": "nonexistent",
        "password": "anypass"
    })
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid credentials"

@pytest.mark.asyncio
async def test_login_missing_identifier_returns_422(client):
    """Test login without identifier returns 422."""
    response = await client.post("/login", data={
        "password": "testpass123"
    })
    
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_login_missing_password_returns_422(client):
    """Test login without password returns 422."""
    response = await client.post("/login", data={
        "username": "testuser"
    })
    
    assert response.status_code == 422
