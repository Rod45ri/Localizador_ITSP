
from flask import Blueprint, request, jsonify

from backend.repositories.dispositivo_repository import (
    registrar_dispositivo,
    consultar_dispositivos,
    consultar_dispositivos_por_mac,
    marcar_dispositivo_conectado,
    registrar_fallo_dispositivo
)
from backend.repositories.ubicacion_repository import (
    #actualizar_fecha_deteccion,
    actualizar_ubicacion_por_zona
)
dispositivo_bp = Blueprint(
    "dispositivos",
    __name__,
    url_prefix="/dispositivos"
)


@dispositivo_bp.route("/", methods=["GET"])
def obtener_dispositivos():
    dispositivos = consultar_dispositivos()
    return jsonify(dispositivos), 200


@dispositivo_bp.route("/registro", methods=["POST"])
def crear_dispositivo():
    datos = request.get_json(silent=True) or {}

    id_personal = datos.get("id_personal")
    direccion_mac = datos.get("direccion_mac", "").strip()

    if not id_personal or not direccion_mac:
        return jsonify({
            "mensaje": "El ID del personal y la dirección MAC son obligatorios."
        }), 400

    if not isinstance(direccion_mac, str):
        return jsonify({
            "mensaje": "La dirección MAC debe ser texto."
        }), 400

    import re

    patron_mac = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"

    if not re.match(patron_mac, direccion_mac):
        return jsonify({
            "mensaje": "La dirección MAC no tiene un formato válido."
        }), 400

    resultado = registrar_dispositivo(
        id_personal,
        direccion_mac
    )

    if not resultado:
        return jsonify({
            "mensaje": "No se pudo registrar el dispositivo."
        }), 400

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente."
    }), 201

from flask import current_app



@dispositivo_bp.route("/escaneo", methods=["POST"])
def recibir_escaneo():
    # Validar token del agente
    token_recibido = request.headers.get("Authorization", "")
    token_esperado = current_app.config.get("AGENT_TOKEN")

    if not token_esperado:
        return jsonify({
            "mensaje": "El servidor no tiene configurado el token del agente."
        }), 500

    if token_recibido != f"Bearer {token_esperado}":
        return jsonify({
            "mensaje": "No autorizado."
        }), 401

    # Recibir dispositivos enviados por el agente
    datos = request.get_json(silent=True) or {}
    dispositivos = datos.get("dispositivos")

    if not isinstance(dispositivos, list):
        return jsonify({
            "mensaje": "Se esperaba una lista de dispositivos."
        }), 400

    # Crear relación entre MAC y zona recibida
    zonas_por_mac = {}

    for dispositivo in dispositivos:
        if not isinstance(dispositivo, dict):
            continue

        mac = dispositivo.get("mac")
        zona = dispositivo.get("zona")

        if isinstance(mac, str) and isinstance(zona, str) and zona.strip():
            zonas_por_mac[mac.upper()] = zona.strip()

    # Obtener MAC válidas
    macs = list(zonas_por_mac.keys())
    macs_detectadas = set(macs)

    # Consultar dispositivos registrados
    registrados = consultar_dispositivos_por_mac(macs)

    ubicaciones_actualizadas = 0

    # Actualizar estado y ubicación del personal
    for dispositivo in registrados:
        if dispositivo.get("activo"):
            marcar_dispositivo_conectado(
                dispositivo["id_dispositivo"]
            )

            mac = dispositivo["direccion_mac"].upper()
            zona = zonas_por_mac.get(mac)

            if zona:
                resultado = actualizar_ubicacion_por_zona(
                    dispositivo["id_personal"],
                    zona
                )

                if resultado:
                    ubicaciones_actualizadas += 1

    # Consultar todos los dispositivos registrados
    todos_registrados = consultar_dispositivos()

    # Registrar fallos de dispositivos que no fueron detectados
    for dispositivo in todos_registrados:
        mac = dispositivo["direccion_mac"].upper()

        if mac not in macs_detectadas and dispositivo["activo"]:
            registrar_fallo_dispositivo(
                dispositivo["id_dispositivo"]
            )

    return jsonify({
        "mensaje": "Escaneo recibido correctamente.",
        "dispositivos_detectados": len(dispositivos),
        "dispositivos_registrados": registrados,
        "ubicaciones_actualizadas": ubicaciones_actualizadas
    }), 200
