import pytest
from httpx import AsyncClient

async def test_register_user(test_app):
    async with AsyncClient(app=test_app, base_url="http://test") as ac:
        response = await ac.post(
            "/api/register",
            json={"username": "testuser", "email": "test@example.com", "password": "testpass"}
        )
    assert response.status_code == 200
