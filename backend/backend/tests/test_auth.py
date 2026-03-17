import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from backend.main import app
from backend.db.models import User

@pytest.mark.asyncio
async def test_register_success(db: AsyncSession):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.post("/api/register", json={
            "username": "alice",
            "email": "alice@test.com",
            "password": "secret123"
        })
    assert res.status_code == 201
    data = res.json()
    assert data["username"] == "alice"
    assert data["email"] == "alice@test.com"
    assert "id" in data

@pytest.mark.asyncio
async def test_register_validation_empty_email(db: AsyncSession):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.post("/api/register", json={
            "username": "",
            "email": "a@test.com",
            "password": "secret123"
        })
    assert res.status_code == 400

@pytest.mark.asyncio
async def test_register_short_password(db: AsyncSession):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.post("/api/register", json={
            "username": "bob",
            "email": "bob@test.com",
            "password": "123"
        })
    assert res.status_code == 400

@pytest.mark.asyncio
async def test_register_duplicate_username(db: AsyncSession):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        await ac.post("/api/register", json={
            "username": "charlie",
            "email": "charlie1@test.com",
            "password": "secret123"
        })
        res = await ac.post("/api/register", json={
            "username": "charlie",
            "email": "charlie2@test.com",
            "password": "secret123"
        })
    assert res.status_code == 400
