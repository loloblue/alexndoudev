import os
from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

_mongo_client: Optional[AsyncIOMotorClient] = None
_db: Optional[AsyncIOMotorDatabase] = None

async def get_db() -> AsyncIOMotorDatabase:
    global _mongo_client, _db
    if _db is None:
        mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017/yungvra")
        _mongo_client = AsyncIOMotorClient(mongo_url)
        db_name = mongo_url.rsplit('/', 1)[-1]
        _db = _mongo_client[db_name]
    return _db
