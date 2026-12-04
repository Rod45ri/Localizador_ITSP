
import requests

from agent.config import AgentConfig


def enviar_dispositivos(dispositivos):
    """
    Envía los dispositivos detectados al servidor Flask.
    """

    if not AgentConfig.SERVER_URL:
        print("Error: SERVER_URL no está configurada.")
        return False

    url = f"{AgentConfig.SERVER_URL.rstrip('/')}/dispositivos/escaneo"

    encabezados = {
        "Authorization": f"Bearer {AgentConfig.AGENT_TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        respuesta = requests.post(
            url,
            json={"dispositivos": dispositivos},
            headers=encabezados,
            timeout=10
        )

        respuesta.raise_for_status()

        print("Respuesta del servidor:", respuesta.json())
        return True

    except requests.RequestException as error:
        print("Error al enviar los dispositivos:", error)
        return False
