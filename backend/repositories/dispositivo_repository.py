
from backend.repositories.database import obtener_conexion


def registrar_dispositivo(id_personal, direccion_mac):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO dispositivos (id_personal, direccion_mac)
            VALUES (%s, %s)
        """

        cursor.execute(
            consulta,
            (id_personal, direccion_mac.upper())
        )

        conexion.commit()
        return True

    except Exception as error:
        print(f"Error al registrar dispositivo: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()



def consultar_dispositivos():
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                d.id_dispositivo,
                d.id_personal,
                p.nombre,
                d.direccion_mac,
                d.activo,
                d.estado_conexion,
                d.fecha_registro
            FROM dispositivos d
            INNER JOIN personal p
                ON d.id_personal = p.id_personal
            ORDER BY p.nombre
        """

        cursor.execute(consulta)
        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar dispositivos: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()

def consultar_dispositivos_por_mac(direcciones_mac):
    conexion = obtener_conexion()

    if not conexion or not direcciones_mac:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        marcadores = ", ".join(["%s"] * len(direcciones_mac))

        consulta = f"""
            SELECT
                id_dispositivo,
                id_personal,
                direccion_mac,
                activo
            FROM dispositivos
            WHERE direccion_mac IN ({marcadores})
        """

        macs = [mac.upper() for mac in direcciones_mac]

        cursor.execute(consulta, macs)

        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar dispositivos por MAC: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()
def marcar_dispositivo_conectado(id_dispositivo):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE dispositivos
            SET
                estado_conexion = 'conectado',
                fallos_consecutivos = 0
            WHERE id_dispositivo = %s
        """

        cursor.execute(consulta, (id_dispositivo,))
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar estado de conexión: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()

def registrar_fallo_dispositivo(id_dispositivo):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE dispositivos
            SET
                fallos_consecutivos = fallos_consecutivos + 1,
                estado_conexion = CASE
                    WHEN fallos_consecutivos + 1 >= 3
                    THEN 'desconectado'
                    ELSE estado_conexion
                END
            WHERE id_dispositivo = %s
        """

        cursor.execute(consulta, (id_dispositivo,))
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al registrar fallo del dispositivo: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()