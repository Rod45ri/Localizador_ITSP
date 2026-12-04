(function () {
    "use strict";

    const toggle = document.querySelector(".boton-menu-movil");
    const backdrop = document.querySelector("[data-cerrar-menu]");
    if (!toggle || !backdrop) return;

    function setMenuOpen(open) {
        document.body.classList.toggle("menu-movil-abierto", open);
        toggle.setAttribute("aria-expanded", String(open));
        toggle.setAttribute("aria-label", open ? "Cerrar menú de navegación" : "Abrir menú de navegación");
    }

    toggle.addEventListener("click", function () {
        setMenuOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    backdrop.addEventListener("click", function () {
        setMenuOpen(false);
    });

    document.querySelectorAll(".menu-inicio a, .navegacion-panel a").forEach(function (link) {
        link.addEventListener("click", function () {
            setMenuOpen(false);
        });
    });

    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape") setMenuOpen(false);
    });

    window.addEventListener("resize", function () {
        if (window.innerWidth > 900) setMenuOpen(false);
    });
})();
