from mcp.server.fastmcp import FastMCP
from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

# importar tools
from tools.users import register_user_tools
from tools.invitations import register_invitation_tools

# Crear servidor MCP
mcp = FastMCP("mongodb-atlas-mcp")

# Conexión a Mongo
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# colecciones
users_collection = db["users"]

# registrar tools
register_user_tools(mcp, users_collection)
register_invitation_tools(mcp)

if __name__ == "__main__":
    print("MCP corriendo...")
    mcp.run()