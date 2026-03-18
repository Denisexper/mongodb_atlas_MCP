import requests

API_URL = "http://localhost:3000/api/invitations"

def register_invitation_tools(mcp):

    @mcp.tool()
    def create_invitation(familia: str, personas: int):
        """Crea una invitación usando el backend"""

        try:
            response = requests.post(
                API_URL,
                json={
                    "familia": familia,
                    "personas": personas
                },
                timeout=5
            )

            if response.status_code != 200:
                return {
                    "error": "Error en API",
                    "status": response.status_code,
                    "detail": response.text
                }

            try:
                return response.json()
            except:
                return {"error": "Respuesta inválida del servidor"}

        except Exception as e:
            return {"error": str(e)}