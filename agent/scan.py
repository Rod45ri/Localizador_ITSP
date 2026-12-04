"""Escaneo ARP activo de la red local con Scapy y Npcap."""

import ipaddress
import threading
import time

from scapy.all import ARP, AsyncSniffer, Ether, sendp
from scapy.interfaces import resolve_iface

from .config import AgentConfig


def escanear_red(network_range, interfaz=None, timeout=3):
    """Envía solicitudes ARP y devuelve las respuestas válidas sin duplicados.

    Se captura por separado del envío para aceptar respuestas Ethernet con
    etiqueta 802.1Q. En la red actual Npcap entrega algunas respuestas como
    Ether/Dot1Q/ARP, que ``srp`` captura pero no empareja con la solicitud
    Ether/ARP por la diferencia en la capa Ethernet.
    """
    sniffer = None

    try:
        red = ipaddress.ip_network(network_range, strict=False)
        interfaz = interfaz or AgentConfig.NETWORK_INTERFACE
        dispositivo = resolve_iface(interfaz)

        ip_local = dispositivo.ip
        mac_local = dispositivo.mac
        if not ip_local or not mac_local:
            raise RuntimeError(
                f"La interfaz {dispositivo.name} no tiene una IP y MAC IPv4 disponibles."
            )

        # Se consulta cada host válido de la subred; no se incluyen las
        # direcciones de red ni broadcast de IPv4.
        solicitudes = [
            Ether(src=mac_local, dst="ff:ff:ff:ff:ff:ff")
            / ARP(
                op="who-has",
                hwsrc=mac_local,
                psrc=ip_local,
                pdst=str(ip_destino),
            )
            for ip_destino in red.hosts()
        ]

        captura_lista = threading.Event()
        sniffer = AsyncSniffer(
            iface=dispositivo,
            filter="arp",
            store=True,
            started_callback=captura_lista.set,
        )
        sniffer.start()

        if not captura_lista.wait(timeout=3):
            raise RuntimeError("Npcap no inició la captura ARP a tiempo.")

        # Una pequeña separación entre broadcasts evita saturar el envío en
        # adaptadores Wi-Fi y deja la captura activa antes de la primera trama.
        sendp(solicitudes, iface=dispositivo, inter=0.01, verbose=False)
        time.sleep(max(0, timeout))
        paquetes = sniffer.stop()
        sniffer = None

        # La identidad del equipo agente proviene directamente de la
        # interfaz seleccionada; no es una respuesta ARP simulada. Se
        # conserva su registro cuando pertenece al rango que este agente escanea.
        encontrados = {}
        if ipaddress.ip_address(ip_local) in red:
            encontrados[ip_local] = {
                "ip": ip_local,
                "mac": mac_local.upper(),
                "zona": AgentConfig.AGENT_ZONE,
            }
        mac_local_normalizada = mac_local.lower()

        for paquete in paquetes:
            try:
                respuesta = paquete.getlayer(ARP)
                if respuesta is None or int(respuesta.op) != 2:
                    continue

                ip_respuesta = str(ipaddress.ip_address(respuesta.psrc))
                if ipaddress.ip_address(ip_respuesta) not in red:
                    continue

                # Solo aceptar respuestas dirigidas a la interfaz que envió
                # las solicitudes, y no tráfico ARP ajeno capturado al mismo tiempo.
                if respuesta.pdst != ip_local:
                    continue
                if str(respuesta.hwdst).lower() != mac_local_normalizada:
                    continue

                mac_respuesta = str(respuesta.hwsrc).upper()
                if not mac_respuesta or mac_respuesta == "00:00:00:00:00:00":
                    continue

                encontrados.setdefault(
                    ip_respuesta,
                    {
                        "ip": ip_respuesta,
                        "mac": mac_respuesta,
                        "zona": AgentConfig.AGENT_ZONE,
                    },
                )
            except (AttributeError, TypeError, ValueError):
                # Una trama ARP malformada no debe invalidar las respuestas
                # válidas ya recibidas durante el barrido.
                continue

        return list(encontrados.values())

    except Exception as error:
        print(f"Error durante el escaneo ARP: {error}")
        return []
    finally:
        if sniffer is not None and getattr(sniffer, "running", False):
            try:
                sniffer.stop()
            except Exception as error:
                print(f"Error al cerrar la captura ARP: {error}")


if __name__ == "__main__":
    dispositivos = escanear_red(
        AgentConfig.NETWORK_RANGE,
        AgentConfig.NETWORK_INTERFACE,
    )

    print("Dispositivos encontrados:")
    for dispositivo in dispositivos:
        print(dispositivo)
