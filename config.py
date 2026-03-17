from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

if not MONGO_URI:
    raise ValueError("Falta MONGO_URI en .env")

if not DB_NAME:
    raise ValueError("Falta DB_NAME en .env")