from pymongo import MongoClient
import os
from dotenv import load_dotenv

import certifi

load_dotenv(override=True)

MONGODB_URI = os.getenv("MONGODB_URI")

client = MongoClient(MONGODB_URI, tlsCAFile=certifi.where())

db = client.agentmart
