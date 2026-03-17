from mcp.server.fastmcp import FastMCP
from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

# Crear servidor MCP
mcp = FastMCP("mongodb-atlas-mcp")

# Conexión a Mongo
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

users_collection = db["users"]

# TOOL: obtener usuarios
@mcp.tool()
def get_users():
    """Obtiene todos los usuarios"""
    
    print("Ejecutando get_users")

    users = list(users_collection.find({}, {"_id": 0}))
    return users

# TOOL: crear usuario
@mcp.tool()
def create_user(name: str, email: str):
    """Crea un usuario"""

    print("Ejecutando create_user")

    user = {
        "name": name,
        "email": email
    }

    users_collection.insert_one(user)

    return {
        "message": "Usuario creado",
        "user": user
    }

if __name__ == "__main__":
    print("MCP corriendo...")
    mcp.run()