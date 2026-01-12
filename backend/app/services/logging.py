
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import get_settings
import logging

settings = get_settings()

class Database:
    client: AsyncIOMotorClient = None
    db = None

db = Database()

async def init_db():
    try:
        # Set a short timeout
        db.client = AsyncIOMotorClient(settings.MONGODB_URL, serverSelectionTimeoutMS=2000)
        # Force connection check
        await db.client.admin.command('ping')
        db.db = db.client[settings.DB_NAME]
        logging.info("Connected to MongoDB")
    except Exception as e:
        logging.warning(f"Could not connect to MongoDB: {e}. Running in non-persistent mode.")
        db.client = None
        db.db = None

async def log_interaction(interaction_data: dict):
    if db.db is not None:
        await db.db[settings.LOG_COLLECTION].insert_one(interaction_data)
