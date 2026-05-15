document.addEventListener("DOMContentLoaded", async () => {
  const token = localStorage.getItem("token");
  const form = document.getElementById("perfilForm");
  const mensaje = document.getElementById("mensaje");
  const btnCerrarSesion = document.getElementById("btnCerrarSesion");

  if (!token) {
    window.location.href = "/paginas/login.html";
    return;
  }

  try {
    const res = await fetch("http://127.0.0.1:8000/api/perfil", {
      method: "GET",
      headers: {
        Authorization: `Bearer ${token}`
      }
    });

    const data = await res.json();

    if (!res.ok) {
      mensaje.textContent = data.detail || "No se pudo cargar el perfil";
      mensaje.style.color = "red";
      return;
    }

    document.getElementById("nombre").value = data.nombre || "";
    document.getElementById("apPaterno").value = data.apPaterno || "";
    document.getElementById("apMaterno").value = data.apMaterno || "";
    document.getElementById("email").value = data.email || "";
    document.getElementById("celular").value = data.celular || "";
    document.getElementById("rol").value = data.rol || "";
    document.getElementById("estado").value = data.estado === 1 ? "Activo" : "Inactivo";
  } catch (error) {
    mensaje.textContent = "Error al cargar el perfil";
    mensaje.style.color = "red";
  }

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const body = {
      nombre: document.getElementById("nombre").value.trim(),
      apPaterno: document.getElementById("apPaterno").value.trim(),
      apMaterno: document.getElementById("apMaterno").value.trim(),
      celular: document.getElementById("celular").value.trim()
    };

    try {
      const res = await fetch("http://127.0.0.1:8000/api/perfil", {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify(body)
      });

      const data = await res.json();

      if (!res.ok) {
        mensaje.textContent = data.detail || "No se pudo actualizar";
        mensaje.style.color = "red";
        return;
      }

      mensaje.textContent = "✅ Perfil actualizado correctamente";
      mensaje.style.color = "green";
    } catch (error) {
      mensaje.textContent = "Error al actualizar el perfil";
      mensaje.style.color = "red";
    }
  });

  btnCerrarSesion.addEventListener("click", () => {
    localStorage.clear();
    window.location.href = "/paginas/login.html";
  });
});