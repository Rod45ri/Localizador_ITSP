
from flask import Flask, render_template, session, redirect, url_for

from backend.repositories.personal_repository import consultar_personal

from backend.config import Config

from backend.routes.usuario_routes import usuario_bp
from backend.routes.personal_routes import personal_bp
from backend.routes.espacio_routes import espacio_bp
from backend.routes.ubicacion_routes import ubicacion_bp
from backend.routes.dispositivo_routes import dispositivo_bp

def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static"
    )

    app.config.from_object(Config)

    app.register_blueprint(usuario_bp)
    app.register_blueprint(personal_bp)
    app.register_blueprint(espacio_bp)
    app.register_blueprint(ubicacion_bp)
    app.register_blueprint(dispositivo_bp)

    @app.route("/")
    def inicio():
        return render_template("inicio.html")



    @app.route("/login-alumnos")
    def login_alumnos():
        return render_template("login_alumnos.html")

    @app.route("/login-personal")
    def login_personal():
        return render_template("login_personal.html")

    @app.route("/panel-alumnos")
    def panel_alumnos():
        if "id_usuario" not in session:
            return redirect(url_for("inicio"))

        if session.get("tipo_usuario") not in ["alumno", "prefecto"]:
            return "Acceso no autorizado.", 403

        return render_template(
            "paneles/panel_alumnos.html",
            usuario=session.get("usuario")
        )


    @app.route("/buscar-personal")
    def buscar_personal():
        if "id_usuario" not in session:
            return redirect(url_for("inicio"))

        if session.get("tipo_usuario") not in ["alumno", "prefecto"]:
            return "Acceso no autorizado.", 403

        return render_template(
            "paneles/buscar_personal.html",
            usuario=session.get("usuario")
        )


    
    @app.route("/mapa-personal")
    def mapa_personal():
        if "id_usuario" not in session:
            return redirect(url_for("inicio"))

        if session.get("tipo_usuario") not in ["alumno", "prefecto"]:
            return "Acceso no autorizado.", 403

        personal = consultar_personal()

        return render_template(
        "paneles/mapa_personal.html",
        usuario=session.get("usuario"),
        personal=personal
    )


    @app.route("/perfil")
    def perfil():
        if "id_usuario" not in session:
            return redirect(url_for("inicio"))

        if session.get("tipo_usuario") not in [
        "alumno", "prefecto", "docente",
        "administrativo", "administrador"
        ]:
            return "Acceso no autorizado.", 403

        return render_template(
        "paneles/perfil_Al.html",
        usuario=session.get("usuario")
        )


    @app.route("/cerrar-sesion")
    def cerrar_sesion():
        session.clear()
        return redirect(url_for("inicio"))

    return app
