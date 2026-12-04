
from backend.repositories.personal_repository import (
    registrar_personal,
    consultar_personal,
    consultar_personal_por_id
)

# El usuario 1 corresponde a prueba_admin
resultado = registrar_personal(
    id_usuario=1,
    nombre="Personal de prueba",
    tipo_personal="administrativo",
    departamento="Sistemas"
)

print("Registro de personal:", resultado)

print("\nPersonal registrado:")
print(consultar_personal())

print("\nConsulta por identificador:")
print(consultar_personal_por_id(1))
