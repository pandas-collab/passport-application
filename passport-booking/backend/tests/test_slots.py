import pytest
from httpx import AsyncClient

async def test_get_slots(test_app):
    async with AsyncClient(app=test_app, base_url="http://test") as ac:
        response = await ac.get("/api/slots", params={"date": "2024-01-01"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)
