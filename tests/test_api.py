import pytest
import redis.asyncio as aioredis
from httpx import AsyncClient
from app.main import app
from app.config import settings

@pytest.fixture(scope="module")
async def redis():
    r = aioredis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        db=1,
        decode_responses=True
    )
    await r.flushdb()
    yield r
    await r.flushdb()

@pytest.mark.asyncio
async def test_crud(redis):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        phone = "+1234567"
        addr = "Test St 1"

        # create
        r = await ac.post("/phones", json={"phone": phone, "address": addr})
        assert r.status_code == 201

        # read
        r = await ac.get(f"/phones/{phone}")
        assert r.status_code == 200
        assert r.json()["address"] == addr

        # update
        r = await ac.put(f"/phones/{phone}", json={"address": "New Address"})
        assert r.status_code == 200

        # delete
        r = await ac.delete(f"/phones/{phone}")
        assert r.status_code == 204
