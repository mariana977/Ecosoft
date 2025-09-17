// Esperar a que cargue todo el DOM
document.addEventListener("DOMContentLoaded", () => {
  console.log("✅ script.js cargado en toda la app");

  // ==============================
  // LOGIN (index.html)
  // ==============================
  const loginForm = document.querySelector("form[action*='login']");
  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      const nombre = loginForm.querySelector("[name='nombre']").value.trim();
      const contraseña = loginForm.querySelector("[name='contraseña_c']").value.trim();

      if (!nombre || !contraseña) {
        e.preventDefault();
        alert("⚠️ Ingresa tu nombre y contraseña.");
      }
    });
  }

  // ==============================
  // REGISTRO (register.html)
  // ==============================
  const registerForm = document.querySelector("form[action*='register']");
  if (registerForm) {
    registerForm.addEventListener("submit", (e) => {
      const tipo = registerForm.querySelector("[name='tipoRegistro']").value;
      const nombre = registerForm.querySelector("[name='nombre']").value.trim();
      const correo = registerForm.querySelector("[name='correo']").value.trim();
      const contraseña = registerForm.querySelector("[name='contraseña_c']").value.trim();

      if (!tipo) {
        e.preventDefault();
        alert("⚠️ Selecciona un tipo de usuario.");
      } else if (!nombre || !correo || !contraseña) {
        e.preventDefault();
        alert("⚠️ Completa todos los campos obligatorios.");
      } else if (contraseña.length < 4) {
        e.preventDefault();
        alert("⚠️ La contraseña debe tener al menos 4 caracteres.");
      }
    });
  }

  // ==============================
  // HOME (home.html) - Pedido
  // ==============================
  const pedidoForm = document.querySelector("form[action*='pedido']");
  if (pedidoForm) {
    pedidoForm.addEventListener("submit", (e) => {
      const cantidadMaterial = pedidoForm.querySelector("[name='cantidad_material']").value;
      const cantidadPacas = pedidoForm.querySelector("[name='cantidad_pacas']").value;

      if (cantidadMaterial <= 0 || cantidadPacas <= 0) {
        e.preventDefault();
        alert("⚠️ Ingresa valores válidos para el pedido.");
      } else {
        alert("📦 Pedido enviado correctamente");
      }
    });
  }

  // ==============================
  // HOME (home.html) - Scroll suave
  // ==============================
  const links = document.querySelectorAll("a[href^='#']");
  links.forEach(link => {
    link.addEventListener("click", (e) => {
      e.preventDefault();
      const target = document.querySelector(link.getAttribute("href"));
      if (target) {
        target.scrollIntoView({ behavior: "smooth" });
      }
    });
  });

  // ==============================
  // HOME (home.html) - Logout
  // ==============================
  const logoutLink = document.querySelector("a[href*='logout']");
  if (logoutLink) {
    logoutLink.addEventListener("click", (e) => {
      if (!confirm("¿Seguro que deseas cerrar sesión?")) {
        e.preventDefault();
      }
    });
  }
});
