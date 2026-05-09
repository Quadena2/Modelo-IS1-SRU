const API = "http://127.0.0.1:8000/api";

async function cargarRoles() {
    const select = document.getElementById("rol_id");
    try {
        const res  = await fetch(`${API}/roles/`);
        const data = await res.json();
        select.innerHTML = data.map(r =>
            `<option value="${r.id}">${r.nombre}${r.descripcion ? ' — ' + r.descripcion : ''}</option>`
        ).join("");
    } catch {
        select.innerHTML = `<option value="">Error al cargar roles</option>`;
    }
}

document.getElementById("formRegistro").addEventListener("submit", async (e) => {
    e.preventDefault();
    const body = {
        nombre:    document.getElementById("nombre").value.trim(),
        apPaterno: document.getElementById("apPaterno").value.trim(),
        email:     document.getElementById("email").value.trim(),
        password:  document.getElementById("password").value,
        rol_id:    parseInt(document.getElementById("rol_id").value)
    };

    if (!body.nombre || !body.apPaterno || !body.email || !body.password) {
        mostrarMensaje("⚠️ Todos los campos son obligatorios", "warning");
        return;
    }

    try {
        const res  = await fetch(`${API}/usuarios/`, {
            method:  "POST",
            headers: { "Content-Type": "application/json" },
            body:    JSON.stringify(body)
        });
        const data = await res.json();
        if (res.ok) {
            mostrarMensaje(`✅ Usuario "${data.nombre} ${data.apPaterno}" registrado correctamente`, "ok");
            document.getElementById("formRegistro").reset();
            cargarRoles();
        } else {
            mostrarMensaje(`❌ ${data.detail}`, "error");
        }
    } catch {
        mostrarMensaje("❌ Error al conectar con el servidor", "error");
    }
});

function mostrarMensaje(texto, tipo) {
    const msg = document.getElementById("mensaje");
    msg.className = `mensaje ${tipo}`;
    msg.textContent = texto;
    setTimeout(() => { msg.className = "mensaje"; msg.textContent = ""; }, 3500);
}

cargarRoles();