from pymongo import MongoClient
from app.core.config import settings

client = MongoClient(settings.mongo_uri)
db = client[settings.mongo_db]

def get_collection(name: str):
    return db[name]
