
from flask import Blueprint, request, jsonify

from backend.repositories.espacio_repository import (
    registrar_espacio,
    consultar_espacios,
    consultar_espacio_por_id,
    actualizar_espacio
)


espacio_bp = Blueprint(
    "espacios",
    __name__,
    url_prefix="/espacios"
)


@espacio_bp.route("/", methods=["GET"])
def listar_espacios():
    espacios = consultar_espacios()
    return jsonify(espacios), 200


@espacio_bp.route("/<int:id_espacio>", methods=["GET"])
def obtener_espacio(id_espacio):
    espacio = consultar_espacio_por_id(id_espacio)

    if espacio:
        return jsonify(espacio), 200

    return jsonify({
        "mensaje": "No se encontró el espacio."
    }), 404


@espacio_bp.route("/registro", methods=["POST"])
def crear_espacio():
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    nombre = datos.get("nombre_espacio")
    tipo = datos.get("tipo_espacio")

    if not nombre or not tipo:
        return jsonify({
            "mensaje": "El nombre y tipo de espacio son obligatorios."
        }), 400

    resultado = registrar_espacio(nombre, tipo)

    if resultado:
        return jsonify({
            "mensaje": "Espacio registrado correctamente."
        }), 201

    return jsonify({
        "mensaje": "No fue posible registrar el espacio."
    }), 400


@espacio_bp.route("/<int:id_espacio>", methods=["PUT"])
def modificar_espacio(id_espacio):
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    nombre = datos.get("nombre_espacio")
    tipo = datos.get("tipo_espacio")

    if not nombre or not tipo:
        return jsonify({
            "mensaje": "El nombre y tipo de espacio son obligatorios."
        }), 400

    resultado = actualizar_espacio(
        id_espacio,
        nombre,
        tipo
    )

    if resultado:
        return jsonify({
            "mensaje": "Espacio actualizado correctamente."
        }), 200

    return jsonify({
        "mensaje": "No fue posible actualizar el espacio."
    }), 400
