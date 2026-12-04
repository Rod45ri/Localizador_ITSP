
import os
from dotenv import load_dotenv

load_dotenv()


class AgentConfig:
    SERVER_URL = os.getenv("SERVER_URL")
    AGENT_TOKEN = os.getenv("AGENT_TOKEN")
    NETWORK_RANGE = os.getenv("NETWORK_RANGE")

    # Interfaz Npcap fijada para este agente. No se selecciona automáticamente.
    NETWORK_INTERFACE = r"\Device\NPF_{765FB490-D292-455D-83EE-2B1EF69F014D}"
    SCAN_INTERVAL = 30

    # Identificación de la zona de este agente
    AGENT_ZONE = os.getenv(
        "AGENT_ZONE",
        "ING. SISTEMAS COMPUTACIONALES"
    )
