import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "gridwatch_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "grid_records")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

print(f"Connected to MongoDB: {DB_NAME}")

for doc in collection.find({}, {"_id": 0}).limit(5):
    print(doc)

client.close()