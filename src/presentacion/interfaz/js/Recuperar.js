document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("recuperarForm");
  const mensaje = document.getElementById("mensaje");

  if (!form || !mensaje) {
    console.log("No se encontró el form o el mensaje");
    return;
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value.trim();

    try {
      const response = await fetch("http://127.0.0.1:8000/api/auth/recuperar", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ email })
      });

      const data = await response.json();

      if (!response.ok) {
        mensaje.textContent = data.detail || "Error al enviar correo";
        mensaje.style.color = "red";
        return;
      }

      mensaje.textContent = data.mensaje || "Si el correo existe, se enviará un enlace";
      mensaje.style.color = "green";
      form.reset();
    } catch (error) {
      mensaje.textContent = "No se pudo conectar al servidor";
      mensaje.style.color = "red";
    }
  });
});