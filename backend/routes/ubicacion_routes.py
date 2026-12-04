
from flask import Blueprint, request, jsonify

from backend.repositories.ubicacion_repository import (
    registrar_ubicacion,
    consultar_ubicaciones,
    consultar_ubicacion_por_personal,
    actualizar_ubicacion
)


ubicacion_bp = Blueprint(
    "ubicaciones",
    __name__,
    url_prefix="/ubicaciones"
)


@ubicacion_bp.route("/", methods=["GET"])
def listar_ubicaciones():
    ubicaciones = consultar_ubicaciones()
    return jsonify(ubicaciones), 200


@ubicacion_bp.route("/<int:id_personal>", methods=["GET"])
def obtener_ubicacion(id_personal):
    ubicacion = consultar_ubicacion_por_personal(id_personal)

    if ubicacion:
        return jsonify(ubicacion), 200

    return jsonify({
        "mensaje": "No se encontró la ubicación del personal."
    }), 404


@ubicacion_bp.route("/registro", methods=["POST"])
def crear_ubicacion():
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    id_personal = datos.get("id_personal")
    id_espacio = datos.get("id_espacio")

    if not id_personal:
        return jsonify({
            "mensaje": "El ID del personal es obligatorio."
        }), 400

    resultado = registrar_ubicacion(
        id_personal,
        id_espacio
    )

    if resultado:
        return jsonify({
            "mensaje": "Ubicación registrada correctamente."
        }), 201

    return jsonify({
        "mensaje": "No fue posible registrar la ubicación."
    }), 400


@ubicacion_bp.route("/<int:id_personal>", methods=["PUT"])
def modificar_ubicacion(id_personal):
    datos = request.get_json()

    if not datos or "id_espacio" not in datos:
        return jsonify({
            "mensaje": "El ID del espacio es obligatorio."
        }), 400

    resultado = actualizar_ubicacion(
        id_personal,
        datos["id_espacio"]
    )

    if resultado:
        return jsonify({
            "mensaje": "Ubicación actualizada correctamente."
        }), 200

    return jsonify({
        "mensaje": "No fue posible actualizar la ubicación."
    }), 400


@ubicacion_bp.route("/mapa", methods=["GET"])
def obtener_datos_mapa():
    ubicaciones = consultar_ubicaciones()

    return jsonify({
        "total": len(ubicaciones),
        "personal": ubicaciones
    }), 200
