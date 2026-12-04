
from backend.repositories.database import obtener_conexion


def registrar_espacio(nombre_espacio, tipo_espacio):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO espacios (nombre_espacio, tipo_espacio)
            VALUES (%s, %s)
        """

        valores = (nombre_espacio, tipo_espacio)

        cursor.execute(consulta, valores)
        conexion.commit()

        return True

    except Exception as error:
        print(f"Error al registrar espacio: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def consultar_espacios():
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_espacio, nombre_espacio, tipo_espacio
            FROM espacios
            ORDER BY nombre_espacio
        """)

        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar espacios: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def consultar_espacio_por_id(id_espacio):
    conexion = obtener_conexion()

    if not conexion:
        return None

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        cursor.execute("""
            SELECT id_espacio, nombre_espacio, tipo_espacio
            FROM espacios
            WHERE id_espacio = %s
        """, (id_espacio,))

        return cursor.fetchone()

    except Exception as error:
        print(f"Error al consultar espacio: {error}")
        return None

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def actualizar_espacio(id_espacio, nombre_espacio, tipo_espacio):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            UPDATE espacios
            SET nombre_espacio = %s,
                tipo_espacio = %s
            WHERE id_espacio = %s
        """, (nombre_espacio, tipo_espacio, id_espacio))

        conexion.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar espacio: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def eliminar_espacio(id_espacio):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            DELETE FROM espacios
            WHERE id_espacio = %s
        """, (id_espacio,))

        conexion.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al eliminar espacio: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()
