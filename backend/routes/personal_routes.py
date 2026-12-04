
from flask import Blueprint, request, jsonify

from backend.repositories.personal_repository import (
    buscar_personal_por_nombre,
    registrar_personal,
    consultar_personal,
    consultar_personal_por_id,
    actualizar_personal,
    buscar_personal_por_nombre
)


personal_bp = Blueprint(
    "personal",
    __name__,
    url_prefix="/personal"
)


@personal_bp.route("/", methods=["GET"])
def listar_personal():
    personal = consultar_personal()
    return jsonify(personal), 200



@personal_bp.route("/buscar", methods=["GET"])
def buscar_personal():
    nombre = request.args.get("nombre", "").strip()

    if not nombre:
        return jsonify({
            "mensaje": "Debes proporcionar un nombre para buscar."
        }), 400

    resultados = buscar_personal_por_nombre(nombre)

    return jsonify(resultados), 200



@personal_bp.route("/<int:id_personal>", methods=["GET"])
def obtener_personal(id_personal):
    persona = consultar_personal_por_id(id_personal)

    if persona:
        return jsonify(persona), 200

    return jsonify({
        "mensaje": "No se encontró el registro de personal."
    }), 404


@personal_bp.route("/registro", methods=["POST"])
def crear_personal():
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    campos = [
        "id_usuario",
        "nombre",
        "tipo_personal",
        "departamento"
    ]

    if any(not datos.get(campo) for campo in campos):
        return jsonify({
            "mensaje": "Faltan campos obligatorios."
        }), 400

    tipo_personal = datos["tipo_personal"]

    if tipo_personal not in ["docente", "administrativo"]:
        return jsonify({
            "mensaje": "Tipo de personal no válido."
        }), 400

    resultado = registrar_personal(
        id_usuario=datos["id_usuario"],
        nombre=datos["nombre"],
        tipo_personal=tipo_personal,
        departamento=datos["departamento"],
        materia_impartida=datos.get("materia_impartida"),
        horario=datos.get("horario"),
        aula=datos.get("aula")
    )

    if resultado:
        return jsonify({
            "mensaje": "Personal registrado correctamente."
        }), 201

    return jsonify({
        "mensaje": "No fue posible registrar el personal."
    }), 400


@personal_bp.route("/<int:id_personal>", methods=["PUT"])
def modificar_personal(id_personal):
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    campos = [
        "nombre",
        "tipo_personal",
        "departamento"
    ]

    if any(not datos.get(campo) for campo in campos):
        return jsonify({
            "mensaje": "Faltan campos obligatorios."
        }), 400

    if datos["tipo_personal"] not in ["docente", "administrativo"]:
        return jsonify({
            "mensaje": "Tipo de personal no válido."
        }), 400

    resultado = actualizar_personal(
        id_personal=id_personal,
        nombre=datos["nombre"],
        tipo_personal=datos["tipo_personal"],
        departamento=datos["departamento"],
        materia_impartida=datos.get("materia_impartida"),
        horario=datos.get("horario"),
        aula=datos.get("aula")
    )

    if resultado:
        return jsonify({
            "mensaje": "Personal actualizado correctamente."
        }), 200

    return jsonify({
        "mensaje": "No fue posible actualizar el personal."
    }), 400
