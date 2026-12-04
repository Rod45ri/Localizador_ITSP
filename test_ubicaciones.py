
from backend.repositories.ubicacion_repository import (
    registrar_ubicacion,
    consultar_ubicaciones,
    consultar_ubicacion_por_personal
)

# Registrar ubicación del personal de prueba
resultado = registrar_ubicacion(
    id_personal=1,
    id_espacio=1
)

print("Registro de ubicación:", resultado)

# Consultar todas las ubicaciones
print("\nUbicaciones registradas:")
print(consultar_ubicaciones())

# Consultar ubicación por personal
print("\nUbicación del personal:")
print(consultar_ubicacion_por_personal(1))
