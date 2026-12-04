
from backend.repositories.espacio_repository import (
    registrar_espacio,
    consultar_espacios,
    consultar_espacio_por_id
)

# Registrar un espacio de prueba
resultado = registrar_espacio(
    "Laboratorio de Sistemas",
    "Laboratorio"
)

print("Registro de espacio:", resultado)

# Consultar todos los espacios
print("\nEspacios registrados:")
print(consultar_espacios())

# Consultar por identificador
print("\nConsulta por identificador:")
print(consultar_espacio_por_id(1))
