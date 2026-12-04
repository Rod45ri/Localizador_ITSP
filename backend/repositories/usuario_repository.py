
from backend.repositories.database import obtener_conexion
from werkzeug.security import generate_password_hash, check_password_hash


def registrar_usuario(usuario, contrasena, tipo_usuario):
    conexion = obtener_conexion()

    if not conexion:
        return False

    try:
        cursor = conexion.cursor()

        contrasena_hash = generate_password_hash(contrasena)

        consulta = """
            INSERT INTO usuarios (usuario, contrasena_hash, tipo_usuario)
            VALUES (%s, %s, %s)
        """

        valores = (usuario, contrasena_hash, tipo_usuario)

        cursor.execute(consulta, valores)
        conexion.commit()

        return True

    except Exception as error:
        print(f"Error al registrar usuario: {error}")
        conexion.rollback()
        return False

    finally:
        cursor.close()
        conexion.close()


def consultar_usuarios():
    conexion = obtener_conexion()

    if not conexion:
        return []

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_usuario, usuario, tipo_usuario
            FROM usuarios
        """)

        usuarios = cursor.fetchall()
        return usuarios

    except Exception as error:
        print(f"Error al consultar usuarios: {error}")
        return []

    finally:
        cursor.close()
        conexion.close()


def verificar_usuario(usuario, contrasena):
    conexion = obtener_conexion()

    if not conexion:
        return None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_usuario, usuario, contrasena_hash, tipo_usuario
            FROM usuarios
            WHERE usuario = %s
        """, (usuario,))

        resultado = cursor.fetchone()

        if resultado and check_password_hash(
            resultado["contrasena_hash"], contrasena
        ):
            resultado.pop("contrasena_hash")
            return resultado

        return None

    except Exception as error:
        print(f"Error al verificar usuario: {error}")
        return None

    finally:
        cursor.close()
        conexion.close()


def consultar_perfil_usuario(id_usuario):
    conexion = obtener_conexion()

    if not conexion:
        return None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
    SELECT
        u.id_usuario,
        u.usuario,
        u.tipo_usuario,
        COALESCE(up.nombre_completo, p.nombre) AS nombre_completo,
        up.matricula,
        up.id_carrera,
        c.nombre_carrera
    FROM usuarios u
    LEFT JOIN usuarios_perfiles up
        ON u.id_usuario = up.id_usuario
    LEFT JOIN personal p
        ON u.id_usuario = p.id_usuario
    LEFT JOIN carreras c
        ON up.id_carrera = c.id_carrera
    WHERE u.id_usuario = %s
"""

        cursor.execute(consulta, (id_usuario,))
        return cursor.fetchone()

    except Exception as error:
        print(f"Error al consultar perfil: {error}")
        return None

    finally:
        cursor.close()
        conexion.close()

def actualizar_nombre_perfil(id_usuario, nombre_completo):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT tipo_usuario
            FROM usuarios
            WHERE id_usuario = %s
        """, (id_usuario,))

        resultado = cursor.fetchone()

        if not resultado:
            return False

        tipo_usuario = resultado[0]

        if tipo_usuario in ["alumno", "prefecto", "administrador"]:
            consulta = """
                UPDATE usuarios_perfiles
                SET nombre_completo = %s
                WHERE id_usuario = %s
            """
        elif tipo_usuario in ["docente", "administrativo"]:
            consulta = """
                UPDATE personal
                SET nombre = %s
                WHERE id_usuario = %s
            """
        else:
            return False

        cursor.execute(consulta, (nombre_completo, id_usuario))

        if cursor.rowcount == 0:
            conexion.rollback()
            return False

        conexion.commit()
        return True

    except Exception as error:
        print(f"Error al actualizar nombre: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()

def cambiar_contrasena_usuario(id_usuario, contrasena_actual, nueva_contrasena):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT contrasena_hash
            FROM usuarios
            WHERE id_usuario = %s
        """, (id_usuario,))

        resultado = cursor.fetchone()

        if not resultado:
            return False

        if not check_password_hash(
            resultado["contrasena_hash"],
            contrasena_actual
        ):
            return False

        nueva_hash = generate_password_hash(nueva_contrasena)

        cursor.execute("""
            UPDATE usuarios
            SET contrasena_hash = %s
            WHERE id_usuario = %s
        """, (nueva_hash, id_usuario))

        conexion.commit()
        return True

    except Exception as error:
        print(f"Error al cambiar contraseña: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()
def consultar_carreras():
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_carrera, nombre_carrera
            FROM carreras
            WHERE activa = TRUE
            ORDER BY nombre_carrera
        """)

        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar carreras: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def actualizar_datos_academicos(id_usuario, matricula, id_carrera):

    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id_perfil
            FROM usuarios_perfiles
            WHERE id_usuario = %s
        """, (id_usuario,))

        perfil = cursor.fetchone()

        if not perfil:
            return False

        cursor.execute("""
            UPDATE usuarios_perfiles
            SET matricula = %s,
                id_carrera = %s
            WHERE id_usuario = %s
        """, (matricula, id_carrera, id_usuario))

        conexion.commit()

        return True

    except Exception as error:
        print(f"Error al actualizar datos académicos: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()

        conexion.close()