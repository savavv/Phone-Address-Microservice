from fastapi import FastAPI, HTTPException, status, Depends
from pydantic import BaseModel, Field, validator
import redis.asyncio as aioredis
from app.config import settings

app = FastAPI(title="Phone -> Address Service")

async def get_redis():
    return app.state.redis

@app.on_event("startup")
async def startup():
    app.state.redis = aioredis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        db=settings.REDIS_DB,
        decode_responses=True
    )
    await app.state.redis.ping()

@app.on_event("shutdown")
async def shutdown():
    await app.state.redis.close()
    await app.state.redis.connection_pool.disconnect()

def key(phone: str) -> str:
    return f"{settings.KEY_PREFIX}{phone}"

class CreateRecord(BaseModel):
    phone: str = Field(..., example="+79251234567")
    address: str = Field(..., example="Moscow, Tverskaya 1")

class UpdateRecord(BaseModel):
    address: str = Field(...)

@app.get("/phones/{phone}")
async def get_address(phone: str, redis=Depends(get_redis)):
    data = await redis.get(key(phone))
    if not data:
        raise HTTPException(404, "Phone not found")
    return {"phone": phone, "address": data}

@app.post("/phones", status_code=201)
async def create_record(record: CreateRecord, redis=Depends(get_redis)):
    created = await redis.setnx(key(record.phone), record.address)
    if not created:
        raise HTTPException(409, "Phone already exists")
    return {"phone": record.phone, "address": record.address}

@app.put("/phones/{phone}")
async def update_address(phone: str, update: UpdateRecord, redis=Depends(get_redis)):
    exists = await redis.exists(key(phone))
    if not exists:
        raise HTTPException(404, "Phone not found")
    await redis.set(key(phone), update.address)
    return {"phone": phone, "address": update.address}

@app.delete("/phones/{phone}", status_code=204)
async def delete_record(phone: str, redis=Depends(get_redis)):
    deleted = await redis.delete(key(phone))
    if deleted == 0:
        raise HTTPException(404, "Phone not found")
    return None
