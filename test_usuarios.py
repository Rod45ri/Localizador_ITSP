
from backend.repositories.usuario_repository import (
    registrar_usuario,
    consultar_usuarios,
    verificar_usuario
)

# Registrar un usuario de prueba
resultado = registrar_usuario(
    "prueba_admin",
    "ClavePrueba123",
    "administrador"
)

print("Registro:", resultado)

# Consultar usuarios
usuarios = consultar_usuarios()
print("Usuarios registrados:", usuarios)

# Verificar credenciales
sesion = verificar_usuario("prueba_admin", "ClavePrueba123")
print("Inicio de sesión:", sesion)
