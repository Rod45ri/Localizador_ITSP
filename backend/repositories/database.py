
import mysql.connector
from backend.config import Config


def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host=Config.MYSQL_HOST or "localhost",
            user=Config.MYSQL_USER or "root",
            password=Config.MYSQL_PASSWORD or "",
            database=Config.MYSQL_DATABASE,
            port=Config.MYSQL_PORT
        )

        return conexion

    except mysql.connector.Error as error:
        print(f"Error al conectar con MySQL: {error}")
        return None
