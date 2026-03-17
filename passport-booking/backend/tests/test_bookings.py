import pytest
from httpx import AsyncClient

async def test_create_booking(test_app, auth_headers):
    async with AsyncClient(app=test_app, base_url="http://test") as ac:
        response = await ac.post(
            "/bookings/",
            params={"slot_id": 1},
            headers=auth_headers
        )
    assert response.status_code == 200
