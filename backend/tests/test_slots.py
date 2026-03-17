import pytest
from httpx import AsyncClient
from sqlalchemy import insert
from backend.core.app import app
from backend.db.session import async_session
from backend.db.models import Slot


@pytest.mark.asyncio
async def test_get_slots_success():
    async with async_session() as db:
        await db.execute(
            insert(Slot).values(
                office_id=1,
                date="2025-06-25",
                start_time="09:00:00",
                end_time="10:00:00",
                booked=False,
            )
        )
        await db.commit()

    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/slots", params={"date": "2025-06-25"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["start_time"] == "09:00:00"
    assert data[0]["end_time"] == "10:00:00"


@pytest.mark.asyncio
async def test_invalid_date_format():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/slots", params={"date": "2025-25-06"})
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_empty_slots():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/api/slots", params={"date": "2099-01-01"})
    assert response.status_code == 200
    assert response.json() == []
