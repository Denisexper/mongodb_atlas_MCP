from bson import ObjectId

def register_user_tools(mcp, users_collection):

    @mcp.tool()
    def create_user(name: str, email: str, password: str, role: str = "admin"):
        """
        Crea un usuario directamente en MongoDB
        """

        if not name.strip() or not email.strip() or not password.strip():
            return {"error": "Faltan campos obligatorios"}

        existing_user = users_collection.find_one({"email": email})
        if existing_user:
            return {"error": "El email ya existe"}

        user = {
            "name": name,
            "email": email,
            "password": password,
            "role": role
        }

        users_collection.insert_one(user)

        return {
            "message": "Usuario creado",
            "user": {
                "name": name,
                "email": email,
                "role": role
            }
        }


    @mcp.tool()
    def get_users():
        """Obtiene todos los usuarios"""

        users = list(users_collection.find({}, {"password": 0}))

        for user in users:
            user["_id"] = str(user["_id"])

        return users