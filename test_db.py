

from backend.repositories.database import obtener_conexion

conexion = obtener_conexion()

if conexion:
    try:
        cursor = conexion.cursor()

        tablas = ["usuarios", "personal", "espacios", "ubicaciones"]

        for tabla in tablas:
            cursor.execute(f"SELECT COUNT(*) FROM {tabla}")
            resultado = cursor.fetchone()

            print(f"Tabla {tabla}: {resultado[0]} registros")

        cursor.close()

    finally:
        conexion.close()
else:
    print("No se pudo conectar con MySQL.")
