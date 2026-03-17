import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession
from backend.main import app
from backend.db.session import get_db

@pytest.mark.asyncio
async def test_forgot_password_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post(
            "/api/forgot-password",
            json={"email": "test@example.com"}
        )
    assert response.status_code in [200, 404]

@pytest.mark.asyncio
async def test_reset_password_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post(
            "/api/reset-password",
            json={"token": "invalid_token", "new_password": "password123"}
        )
    assert response.status_code == 400
