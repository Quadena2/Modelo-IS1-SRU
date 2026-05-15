document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("resetForm");
  const mensaje = document.getElementById("mensaje");

  if (!form || !mensaje) return;

  const params = new URLSearchParams(window.location.search);
  const token = params.get("token");

  if (!token) {
    mensaje.textContent = "Token no encontrado en la URL";
    mensaje.style.color = "red";
    return;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const nueva_password = document.getElementById("nueva_password").value;
    const confirmar_password = document.getElementById("confirmar_password").value;

    try {
      const res = await fetch("http://127.0.0.1:8000/api/auth/resetear", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          token,
          nueva_password,
          confirmar_password
        })
      });

      const data = await res.json();

      if (!res.ok) {
        mensaje.textContent = data.detail || "No se pudo actualizar la contraseña";
        mensaje.style.color = "red";
        return;
      }

      mensaje.textContent = data.mensaje || "Contraseña actualizada correctamente";
      mensaje.style.color = "green";
      form.reset();

      setTimeout(() => {
        window.location.href = "/login.html";
        }, 1500);

    } catch (error) {
      mensaje.textContent = "Error al conectar con el servidor";
      mensaje.style.color = "red";
    }
  });
});