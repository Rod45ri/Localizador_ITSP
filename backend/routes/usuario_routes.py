
from flask import Blueprint, request, jsonify, session, redirect, url_for
from backend.repositories.usuario_repository import (
    registrar_usuario,
    consultar_usuarios,
    verificar_usuario,
    consultar_perfil_usuario,
    actualizar_nombre_perfil,
    cambiar_contrasena_usuario,
    consultar_carreras,
    actualizar_datos_academicos
)


usuario_bp = Blueprint("usuarios", __name__, url_prefix="/usuarios")


@usuario_bp.route("/", methods=["GET"])
def listar_usuarios():
    usuarios = consultar_usuarios()

    return jsonify(usuarios), 200


@usuario_bp.route("/registro", methods=["POST"])
def crear_usuario():
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    usuario = datos.get("usuario")
    contrasena = datos.get("contrasena")
    tipo_usuario = datos.get("tipo_usuario")

    if not usuario or not contrasena or not tipo_usuario:
        return jsonify({
            "mensaje": "Todos los campos son obligatorios."
        }), 400

    resultado = registrar_usuario(
        usuario,
        contrasena,
        tipo_usuario
    )

    if resultado:
        return jsonify({
            "mensaje": "Usuario registrado correctamente."
        }), 201

    return jsonify({
        "mensaje": "No fue posible registrar el usuario."
    }), 400


@usuario_bp.route("/login", methods=["POST"])
def iniciar_sesion():
    datos = request.get_json()

    if not datos:
        return jsonify({
            "mensaje": "No se recibieron datos."
        }), 400

    usuario = datos.get("usuario")
    contrasena = datos.get("contrasena")

    if not usuario or not contrasena:
        return jsonify({
            "mensaje": "Usuario y contraseña son obligatorios."
        }), 400

    resultado = verificar_usuario(usuario, contrasena)

    if resultado:
        return jsonify({
            "mensaje": "Inicio de sesión correcto.",
            "usuario": resultado
        }), 200

    return jsonify({
        "mensaje": "Credenciales incorrectas."
    }), 401

@usuario_bp.route("/acceso-web", methods=["POST"])
def acceso_web():
    usuario = request.form.get("usuario")
    contrasena = request.form.get("contrasena")

    if not usuario or not contrasena:
        return "Debes ingresar usuario y contraseña.", 400

    resultado = verificar_usuario(usuario, contrasena)

    if not resultado:
        return "Usuario o contraseña incorrectos.", 401

    session["id_usuario"] = resultado["id_usuario"]
    session["usuario"] = resultado["usuario"]
    session["tipo_usuario"] = resultado["tipo_usuario"]

    tipo_usuario = resultado["tipo_usuario"]

    if tipo_usuario in ["alumno", "prefecto"]:
        return redirect(url_for("panel_alumnos"))

    elif tipo_usuario == "docente":
        return redirect(url_for("inicio"))

    elif tipo_usuario == "administrativo":
        return redirect(url_for("inicio"))

    elif tipo_usuario == "administrador":
        return redirect(url_for("inicio"))

    session.clear()
    return "Tipo de usuario no válido.", 403
@usuario_bp.route("/perfil", methods=["GET"])
def obtener_perfil():
    if "id_usuario" not in session:
        return jsonify({"mensaje": "Debes iniciar sesión."}), 401

    perfil = consultar_perfil_usuario(session["id_usuario"])

    if not perfil:
        return jsonify({"mensaje": "No se encontró el perfil."}), 404

    return jsonify(perfil), 200

@usuario_bp.route("/perfil/nombre", methods=["PUT"])
def editar_nombre_perfil():
    if "id_usuario" not in session:
        return jsonify({"mensaje": "Debes iniciar sesión."}), 401

    datos = request.get_json()

    if not datos:
        return jsonify({"mensaje": "No se recibieron datos."}), 400

    nombre = datos.get("nombre_completo", "").strip()

    if not nombre:
        return jsonify({"mensaje": "El nombre es obligatorio."}), 400

    if len(nombre) > 150:
        return jsonify({"mensaje": "El nombre no debe superar 150 caracteres."}), 400

    resultado = actualizar_nombre_perfil(
        session["id_usuario"],
        nombre
    )

    if resultado:
        return jsonify({"mensaje": "Nombre actualizado correctamente."}), 200

    return jsonify({"mensaje": "No fue posible actualizar el nombre."}), 400


@usuario_bp.route("/carreras", methods=["GET"])
def obtener_carreras():
    if "id_usuario" not in session:
        return jsonify({
            "mensaje": "Debes iniciar sesión."
        }), 401

    if session.get("tipo_usuario") != "alumno":
        return jsonify({
            "mensaje": "Esta consulta solo está disponible para alumnos."
        }), 403

    carreras = consultar_carreras()

    return jsonify(carreras), 200

@usuario_bp.route("/perfil/datos-academicos", methods=["PUT"])
def guardar_datos_academicos():

    if "id_usuario" not in session:
        return jsonify({"mensaje": "Sesión no válida."}), 401

    if session.get("tipo_usuario") != "alumno":
        return jsonify({"mensaje": "No tienes permiso para modificar estos datos."}), 403

    datos = request.get_json()

    matricula = datos.get("matricula", "").strip()
    id_carrera = datos.get("id_carrera")

    if not matricula:
        return jsonify({"mensaje": "La matrícula es obligatoria."}), 400

    if len(matricula) > 30:
        return jsonify({"mensaje": "La matrícula no puede superar los 30 caracteres."}), 400

    try:
        id_carrera = int(id_carrera)
    except (TypeError, ValueError):
        return jsonify({"mensaje": "Selecciona una carrera válida."}), 400

    carreras = consultar_carreras()

    if not any(int(c["id_carrera"]) == id_carrera for c in carreras):
        return jsonify({"mensaje": "La carrera seleccionada no es válida."}), 400

    actualizado = actualizar_datos_academicos(
        session["id_usuario"],
        matricula,
        id_carrera
    )

    if not actualizado:
        return jsonify({"mensaje": "No fue posible actualizar los datos académicos."}), 500

    return jsonify({"mensaje": "Datos académicos actualizados correctamente."}), 200