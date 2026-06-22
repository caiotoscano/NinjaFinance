#criando conexão com logs MONGODB
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def get_mongo_database():
    mongo_uri = os.getenv("MONGO_URI")
    mongo_database = os.getenv("MONGO_DATABASE")

    client = MongoClient(mongo_uri)
    return client[mongo_database]