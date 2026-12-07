
from backend.repositories.database import obtener_conexion


def registrar_personal(
    id_usuario,
    nombre,
    tipo_personal,
    departamento,
    materia_impartida=None,
    horario=None,
    aula=None
):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            INSERT INTO personal (
                id_usuario,
                nombre,
                tipo_personal,
                departamento,
                materia_impartida,
                horario,
                aula
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        valores = (
            id_usuario,
            nombre,
            tipo_personal,
            departamento,
            materia_impartida,
            horario,
            aula
        )

        cursor.execute(consulta, valores)
        conexion.commit()

        return True

    except Exception as error:
        print(f"Error al registrar personal: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()



def consultar_personal():
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT
                p.id_personal,
                p.id_usuario,
                u.usuario,
                u.tipo_usuario,
                p.nombre,
                p.tipo_personal,
                p.departamento,
                p.materia_impartida,
                p.horario,
                p.aula,
                d.estado_conexion
            FROM personal p
            INNER JOIN usuarios u
                ON p.id_usuario = u.id_usuario
            LEFT JOIN dispositivos d
                ON p.id_personal = d.id_personal
                AND d.activo = TRUE
            ORDER BY p.nombre
        """

        cursor.execute(consulta)
        return cursor.fetchall()

    except Exception as error:
        print(f"Error al consultar personal: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()



def consultar_personal_por_id(id_personal):
    conexion = obtener_conexion()

    if not conexion:
        return None

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
            SELECT *
            FROM personal
            WHERE id_personal = %s
        """

        cursor.execute(consulta, (id_personal,))
        return cursor.fetchone()

    except Exception as error:
        print(f"Error al consultar personal: {error}")
        return None

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def actualizar_personal(
    id_personal,
    nombre,
    tipo_personal,
    departamento,
    materia_impartida=None,
    horario=None,
    aula=None
):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        consulta = """
            UPDATE personal
            SET
                nombre = %s,
                tipo_personal = %s,
                departamento = %s,
                materia_impartida = %s,
                horario = %s,
                aula = %s
            WHERE id_personal = %s
        """

        valores = (
            nombre,
            tipo_personal,
            departamento,
            materia_impartida,
            horario,
            aula,
            id_personal
        )

        cursor.execute(consulta, valores)
        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al actualizar personal: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def eliminar_personal(id_personal):
    conexion = obtener_conexion()

    if not conexion:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        cursor.execute(
            "DELETE FROM personal WHERE id_personal = %s",
            (id_personal,)
        )

        conexion.commit()
        return cursor.rowcount > 0

    except Exception as error:
        print(f"Error al eliminar personal: {error}")
        conexion.rollback()
        return False

    finally:
        if cursor:
            cursor.close()
        conexion.close()


def buscar_personal_por_nombre(nombre):
    conexion = obtener_conexion()

    if not conexion:
        return []

    cursor = None

    try:
        cursor = conexion.cursor(dictionary=True)

        consulta = """
    SELECT
        p.id_personal,
        p.nombre,
        p.tipo_personal,
        p.departamento,
        p.materia_impartida,
        p.horario,
        p.aula,
        d.estado_conexion,
        u.id_espacio,
        e.nombre_espacio,
        e.tipo_espacio
    FROM personal p
    LEFT JOIN dispositivos d
        ON p.id_personal = d.id_personal
        AND d.activo = TRUE
    LEFT JOIN ubicaciones u
        ON p.id_personal = u.id_personal
    LEFT JOIN espacios e
        ON u.id_espacio = e.id_espacio
    WHERE CONVERT(TRIM(p.nombre) USING utf8mb4) COLLATE utf8mb4_unicode_ci
        LIKE CONVERT(%s USING utf8mb4) COLLATE utf8mb4_unicode_ci
    ORDER BY p.nombre
"""

        nombre_busqueda = " ".join(nombre.split())
        cursor.execute(consulta, (f"%{nombre_busqueda}%",))

        return cursor.fetchall()

    except Exception as error:
        print(f"Error al buscar personal: {error}")
        return []

    finally:
        if cursor:
            cursor.close()
        conexion.close()

