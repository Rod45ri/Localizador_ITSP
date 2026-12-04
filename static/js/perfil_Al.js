
document.addEventListener("DOMContentLoaded", function () {

    const formularioPerfil = document.getElementById("formulario-perfil");
    const formularioContrasena = document.getElementById("formulario-contrasena");

    const mensaje = document.getElementById("mensaje-perfil");

    const nombre = document.getElementById("nombre-completo");
    const usuario = document.getElementById("usuario-perfil");
    const tipoUsuario = document.getElementById("tipo-usuario");
    const matricula = document.getElementById("matricula");
    const carrera = document.getElementById("carrera");
    const datosAcademicos = document.getElementById("datos-academicos");
    const btnGuardarAcademicos = document.getElementById("btn-guardar-academicos");
    console.log("Botón de datos académicos:", btnGuardarAcademicos);

    // MOSTRAR MENSAJES AL USUARIO
function mostrarMensaje(texto, correcto = true) {
    mensaje.textContent = texto;
    mensaje.style.color = correcto ? "green" : "red";
}

    
async function cargarPerfil() {
    try {
        const respuesta = await fetch("/usuarios/perfil");
        const datos = await respuesta.json();

        if (!respuesta.ok) {
            mostrarMensaje(datos.mensaje, false);
            return;
        }

        nombre.value = datos.nombre_completo || "";
        usuario.value = datos.usuario || "";
        tipoUsuario.value = datos.tipo_usuario || "";

        const esAlumno = datos.tipo_usuario === "alumno";

        datosAcademicos.style.display = esAlumno ? "block" : "none";

        if (esAlumno) {
            matricula.value = datos.matricula || "";

            await cargarCarreras(datos.id_carrera);
        }

    } catch (error) {
        mostrarMensaje("No fue posible cargar el perfil.", false);
    }
}

// CONSULTAR Y MOSTRAR LAS CARRERAS
async function cargarCarreras(idCarreraSeleccionada) {
    const respuesta = await fetch("/usuarios/carreras");
    const carreras = await respuesta.json();

    if (!respuesta.ok) {
        mostrarMensaje("No fue posible cargar las carreras.", false);
        return;
    }

    carrera.innerHTML = '<option value="">Selecciona tu carrera</option>';

    carreras.forEach(function (item) {
        const opcion = document.createElement("option");

        opcion.value = item.id_carrera;
        opcion.textContent = item.nombre_carrera;

        if (String(item.id_carrera) === String(idCarreraSeleccionada)) {
            opcion.selected = true;
        }

        carrera.appendChild(opcion);
    });
}

    cargarPerfil();

// GUARDAR DATOS ACADÉMICOS
btnGuardarAcademicos.addEventListener("click", async function () {

    const datos = {
    matricula: matricula.value.trim(),
    id_carrera: carrera.value
};

    console.log("Datos académicos enviados:", datos);
    try {
        const respuesta = await fetch("/usuarios/perfil/datos-academicos", {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(datos)
        });

        const resultado = await respuesta.json();

        if (!respuesta.ok) {
    console.error("Error al guardar:", resultado);
    console.log("Matrícula enviada:", datos.matricula);
    console.log("Carrera enviada:", datos.id_carrera);

    mostrarMensaje(resultado.mensaje, false);
    return;
}

        mostrarMensaje(resultado.mensaje, true);

    } catch (error) {
        mostrarMensaje("No fue posible guardar los datos académicos.", false);
    }

});

});
