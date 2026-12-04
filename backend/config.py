
import os
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "clave-desarrollo-local")
    
    MYSQL_HOST = os.getenv("MYSQL_HOST")
    MYSQL_USER = os.getenv("MYSQL_USER")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
    MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "localizador_itsp")
    MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))

    AGENT_TOKEN = os.getenv("AGENT_TOKEN")
