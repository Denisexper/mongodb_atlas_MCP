def register_user_tools(server, users_collection):

    @server.tool()
    def get_users():
        """Obtiene todos los usuarios"""
        
        print("Ejecutando get_users")

        users = list(users_collection.find({}, {"_id": 0}))
        return users

    @server.tool()
    def create_user(name: str, email: str):
        """Crea un nuevo usuario"""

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