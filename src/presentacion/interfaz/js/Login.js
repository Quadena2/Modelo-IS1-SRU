document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("loginForm");
  const mensaje = document.getElementById("mensaje");

  if (!form || !mensaje) {
    console.log("No se encontró el form o el mensaje");
    return;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    try {
      const res = await fetch("http://127.0.0.1:8000/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });

      const data = await res.json();

      if (!res.ok) {
        mensaje.textContent = data.detail || "Credenciales incorrectas";
        mensaje.style.color = "red";
        return;
      }

      const rol = (data.rol || data.rol_nombre || data.role || "").toLowerCase().trim();

      localStorage.setItem("token", data.token_acceso || "");
      localStorage.setItem("rol", rol);
      localStorage.setItem("usuario_id", data.usuario_id || "");
      localStorage.setItem("nombre", data.nombre || "");

      if (rol === "admin") {
        window.location.replace("/paginas/admin.html");
      } else if (rol === "funcionario"){
        window.location.replace("/paginas/funcionario.html");
      } else {
        window.location.replace("paginas/ciudadano.html")
      }
    } catch (error) {
      mensaje.textContent = "Error al conectar con el servidor";
      mensaje.style.color = "red";
    }
  });
});