from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

uri = os.environ["MONGO_URI"]

client = MongoClient(uri)

print(client.admin.command("ping"))