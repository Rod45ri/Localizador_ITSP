
import ipaddress

from .config import AgentConfig


def identificar_zona(ip):
    """
    Identifica la zona a la que pertenece una dirección IP.
    """

    try:
        direccion = ipaddress.ip_address(ip)

        for red, zona in AgentConfig.ZONES.items():
            if direccion in ipaddress.ip_network(red):
                return zona

        return "Zona desconocida"

    except ValueError:
        return "IP inválida"
