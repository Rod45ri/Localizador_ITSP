
from backend.repositories.database import obtener_conexion


def registrar_ubicacion(id_personal, id_espacio=None):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO ubicaciones (id_personal, id_espacio)
            VALUES (%s, %s)
        """

        cursor.execute(consulta, (id_personal, id_espacio))
        conexion.commit()

        return True

    except Exception as error:
        print(f"Error al registrar ubicación: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()





def consultar_ubicaciones():
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                u.id_ubicacion,
                u.id_personal,
                p.nombre AS nombre_personal,
                p.tipo_personal,
                u.id_espacio,
                e.nombre_espacio,
                d.estado_conexion,
                u.fecha_actualizacion
            FROM ubicaciones u
            INNER JOIN personal p
                ON u.id_personal = p.id_personal
            LEFT JOIN espacios e
                ON u.id_espacio = e.id_espacio
            INNER JOIN dispositivos d
                ON u.id_personal = d.id_personal
            ORDER BY u.fecha_actualizacion DESC
        """

        cursor.execute(consulta)
        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar ubicaciones: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()




def consultar_ubicacion_por_personal(id_personal):
    conexion = obtener_conexion()

    if not conexion:
        return None

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                u.id_ubicacion,
                u.id_personal,
                p.nombre AS nombre_personal,
                p.tipo_personal,
                u.id_espacio,
                e.nombre_espacio,
                e.tipo_espacio,
                u.fecha_actualizacion
            FROM ubicaciones u
            INNER JOIN personal p
                ON u.id_personal = p.id_personal
            LEFT JOIN espacios e
                ON u.id_espacio = e.id_espacio
            WHERE u.id_personal = %s
        """

        cursor.execute(consulta, (id_personal,))
        return cursor.fetchone()

    except Exception as error:
        print(f"Error al consultar ubicación: {error}")
        return None

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def actualizar_ubicacion(id_personal, id_espacio):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE ubicaciones
            SET id_espacio = %s,
                fecha_actualizacion = CURRENT_TIMESTAMP
            WHERE id_personal = %s
        """

        cursor.execute(consulta, (id_espacio, id_personal))
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar ubicación: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def eliminar_ubicacion(id_personal):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute("""
            DELETE FROM ubicaciones
            WHERE id_personal = %s
        """, (id_personal,))

        conexion.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al eliminar ubicación: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()
def actualizar_fecha_deteccion(id_personal):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE ubicaciones
            SET fecha_actualizacion = CURRENT_TIMESTAMP
            WHERE id_personal = %s
        """

        cursor.execute(consulta, (id_personal,))
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar fecha de detección: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def actualizar_ubicacion_por_zona(id_personal, nombre_zona):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        # Buscar el espacio correspondiente al nombre de la zona.
        cursor.execute("""
            SELECT id_espacio
            FROM espacios
            WHERE nombre_espacio = %s
            LIMIT 1
        """, (nombre_zona,))

        espacio = cursor.fetchone()

        if not espacio:
            print(f"No se encontró el espacio: {nombre_zona}")
            return False

        id_espacio = espacio["id_espacio"]

        # Actualizar la ubicación del personal.
        cursor.execute("""
            UPDATE ubicaciones
            SET id_espacio = %s,
                fecha_actualizacion = CURRENT_TIMESTAMP
            WHERE id_personal = %s
        """, (id_espacio, id_personal))

        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar ubicación por zona: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()
