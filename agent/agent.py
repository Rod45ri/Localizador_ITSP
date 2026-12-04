
from .scan import escanear_red
from .config import AgentConfig
from .server import enviar_dispositivos
import time


def main():
    print("Agente de localización iniciado.")
    print("Adaptador seleccionado: Intel(R) Wi-Fi 6 AX201 160MHz")
    print(f"Red configurada: {AgentConfig.NETWORK_RANGE}")
    print(f"Zona asignada: {AgentConfig.AGENT_ZONE}")
    print(f"Intervalo de escaneo: {AgentConfig.SCAN_INTERVAL} segundos")

    while True:
        print(f"\nEscaneando {AgentConfig.NETWORK_RANGE}...")

        dispositivos = escanear_red(
            AgentConfig.NETWORK_RANGE,
            AgentConfig.NETWORK_INTERFACE,
        )

        print("Dispositivos encontrados:", dispositivos)

        if dispositivos:
            print("\nEnviando dispositivos al servidor...")
            enviar_dispositivos(dispositivos)
        else:
            print("\nNo se detectaron dispositivos.")

        print(f"\nPróximo escaneo en {AgentConfig.SCAN_INTERVAL} segundos.")
        time.sleep(AgentConfig.SCAN_INTERVAL)


if __name__ == "__main__":
    main()
