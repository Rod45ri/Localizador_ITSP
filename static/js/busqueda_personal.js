
document.addEventListener("DOMContentLoaded", function () {

    const formulario = document.getElementById("formulario-busqueda");
    const campoNombre = document.getElementById("nombre-personal");
    const listaResultados = document.getElementById("lista-resultados");
    const botonLimpiar = document.getElementById("btn-limpiar");

    const contenedorMapa = document.getElementById("contenedor-mapa-busqueda");
    const informacionUbicacion = document.getElementById("informacion-ubicacion");

    if (!formulario || !campoNombre || !listaResultados) {
        return;
    }

    // OCULTAR MAPA
    function ocultarMapa() {
        if (contenedorMapa) {
            contenedorMapa.hidden = true;
        }

        if (informacionUbicacion) {
            informacionUbicacion.textContent =
                "Aquí se mostrará la ubicación de la persona encontrada.";
        }
    }

    // BUSCAR PERSONAL
    formulario.addEventListener("submit", async function (evento) {

        evento.preventDefault();

        const nombre = campoNombre.value.trim();

        ocultarMapa();

        if (!nombre) {
            listaResultados.textContent = "Escribe un nombre para buscar.";
            return;
        }

        listaResultados.textContent = "Buscando personal...";

        try {
            const respuesta = await fetch(
                `/personal/buscar?nombre=${encodeURIComponent(nombre)}`
            );

            const resultados = await respuesta.json();

            if (!respuesta.ok) {
                listaResultados.textContent =
                    resultados.mensaje || "No fue posible realizar la búsqueda.";
                return;
            }

            listaResultados.innerHTML = "";

            if (resultados.length === 0) {
                listaResultados.textContent =
                    "No se encontró personal con ese nombre.";
                return;
            }

            resultados.forEach(function (persona) {

                const tarjeta = document.createElement("article");
                tarjeta.classList.add("resultado-personal");

                const titulo = document.createElement("h3");
                titulo.textContent = persona.nombre;

                const estado = document.createElement("p");

                if (persona.estado_conexion === "conectado") {
                    estado.textContent = "Estado: Conectado";
                    estado.classList.add("estado-conectado");

                } else if (persona.estado_conexion === "desconectado") {
                    estado.textContent = "Estado: Desconectado";
                    estado.classList.add("estado-desconectado");

                } else {
                    estado.textContent = "Estado: Sin dispositivo registrado";
                    estado.classList.add("estado-sin-dispositivo");
                }

                const tipo = document.createElement("p");
                tipo.textContent = "Tipo de personal: " + persona.tipo_personal;

                const departamento = document.createElement("p");
                departamento.textContent = "Departamento: " + persona.departamento;

                const materia = document.createElement("p");
                materia.textContent =
                    "Materia: " + (persona.materia_impartida || "No especificada");

                const horario = document.createElement("p");
                horario.textContent =
                    "Horario: " + (persona.horario || "No especificado");

                const aula = document.createElement("p");
                aula.textContent =
                    "Aula: " + (persona.aula || "No especificada");

                const espacio = document.createElement("p");
                espacio.textContent =
                    "Ubicación: " + (persona.nombre_espacio || "Sin ubicación asignada");

                tarjeta.append(
                    titulo,
                    estado,
                    tipo,
                    departamento,
                    materia,
                    horario,
                    aula,
                    espacio
                );

                listaResultados.appendChild(tarjeta);
            });

            // MOSTRAR CONTENEDOR DEL MAPA
            if (contenedorMapa) {
                contenedorMapa.hidden = false;
            }

            if (informacionUbicacion) {
                informacionUbicacion.textContent =
                    "Persona encontrada: " + resultados[0].nombre +
                    ". Espacio asignado: " +
                    (resultados[0].nombre_espacio || "Sin ubicación asignada") + ".";
            }

        } catch (error) {

            console.error("Error al buscar personal:", error);

            listaResultados.textContent =
                "Ocurrió un error al consultar el personal.";

            ocultarMapa();
        }
    });

    // LIMPIAR BÚSQUEDA
    if (botonLimpiar) {

        botonLimpiar.addEventListener("click", function () {

            campoNombre.value = "";

            listaResultados.innerHTML = `
                <p>
                    Escribe el nombre de una persona para consultar
                    su información y ubicación.
                </p>
            `;

            ocultarMapa();

            campoNombre.focus();
        });
    }

    // ESTADO INICIAL
    ocultarMapa();

});
