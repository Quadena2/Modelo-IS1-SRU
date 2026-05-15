console.log("Registro.js cargado");

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("registroForm");
  const mensaje = document.getElementById("mensaje");

  if (!form) {
    console.error("No existe registroForm");
    return;
  }

  cargarRoles();

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const nombre = document.getElementById("nombre").value.trim();
    const apPaterno = document.getElementById("apPaterno").value.trim();
    const apMaterno = document.getElementById("apMaterno").value.trim();
    const email = document.getElementById("email").value.trim();
    const celular = document.getElementById("celular").value.trim();
    const password = document.getElementById("password").value;
    const rol_id = parseInt(document.getElementById("rol_id").value);

    if (!nombre || !apPaterno || !apMaterno || !email || !celular || !password || !rol_id) {
      mensaje.textContent = "⚠️ Todos los campos son obligatorios";
      mensaje.style.color = "orange";
      return;
    }

    try {
      const res = await fetch("http://127.0.0.1:8000/api/auth/registro", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          nombre,
          apPaterno,
          apMaterno,
          email,
          celular,
          password,
          rol_id
        })
      });

      const data = await res.json();

      if (res.ok) {
        mensaje.textContent = "✅ Usuario registrado correctamente";
        mensaje.style.color = "green";
        form.reset();
        cargarRoles();
      } else {
        mensaje.textContent = `❌ ${data.detail || "Error al registrar"}`;
        mensaje.style.color = "red";
      }
    } catch (error) {
      console.error(error);
      mensaje.textContent = "❌ Error al conectar con el servidor";
      mensaje.style.color = "red";
    }
  });
});

async function cargarRoles() {
  const select = document.getElementById("rol_id");

  try {
    const res = await fetch("http://127.0.0.1:8000/api/roles/");
    const data = await res.json();

    select.innerHTML = `<option value="">Seleccione un rol</option>` +
      data.map(r => `<option value="${r.id}">${r.nombre}${r.descripcion ? " — " + r.descripcion : ""}</option>`).join("");
  } catch (error) {
    console.error(error);
    select.innerHTML = `<option value="">Error al cargar roles</option>`;
  }
}