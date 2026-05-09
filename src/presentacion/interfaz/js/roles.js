const API = "http://127.0.0.1:8000/api";
let rolIdEliminar = null;

async function cargarRoles() {
    const tbody = document.getElementById("tablaRoles");
    tbody.innerHTML = `<tr><td colspan="4" class="table-empty">Cargando...</td></tr>`;
    try {
        const res  = await fetch(`${API}/roles/`);
        const data = await res.json();
        if (!data.length) {
            tbody.innerHTML = `<tr><td colspan="4" class="table-empty">No hay roles registrados</td></tr>`;
            return;
        }
        tbody.innerHTML = data.map(r => `
            <tr>
                <td class="mono">#${r.id}</td>
                <td>${r.nombre}</td>
                <td>${r.descripcion ?? "—"}</td>
                <td>
                    <div class="actions-col">
                        <button class="btn btn-warning btn-sm"
                                onclick="cargarEditar(${r.id}, '${r.nombre}', '${r.descripcion ?? ''}')">
                            ✏️ Editar
                        </button>
                        <button class="btn btn-danger btn-sm" onclick="abrirModal(${r.id})">
                            🗑️ Eliminar
                        </button>
                    </div>
                </td>
            </tr>
        `).join("");
    } catch {
        tbody.innerHTML = `<tr><td colspan="4" class="table-empty">❌ Error al cargar roles</td></tr>`;
    }
}

document.getElementById("formRol").addEventListener("submit", async (e) => {
    e.preventDefault();
    const id          = document.getElementById("rol_id_editar").value;
    const nombre      = document.getElementById("nombre").value.trim();
    const descripcion = document.getElementById("descripcion").value.trim();

    if (!nombre) { mostrarMensaje("⚠️ El nombre del rol es obligatorio", "warning"); return; }

    const esEdicion = id !== "";
    try {
        const res  = await fetch(esEdicion ? `${API}/roles/${id}` : `${API}/roles/`, {
            method:  esEdicion ? "PUT" : "POST",
            headers: { "Content-Type": "application/json" },
            body:    JSON.stringify({ nombre, descripcion: descripcion || null })
        });
        const data = await res.json();
        if (res.ok) {
            mostrarMensaje(`✅ Rol "${data.nombre}" ${esEdicion ? "actualizado" : "creado"} correctamente`, "ok");
            limpiarFormulario();
            cargarRoles();
        } else {
            mostrarMensaje(`❌ ${data.detail}`, "error");
        }
    } catch { mostrarMensaje("❌ Error al conectar con el servidor", "error"); }
});

function cargarEditar(id, nombre, descripcion) {
    document.getElementById("rol_id_editar").value   = id;
    document.getElementById("nombre").value          = nombre;
    document.getElementById("descripcion").value     = descripcion;
    document.getElementById("formTitle").textContent = "✏️ Editar Rol";
    window.scrollTo({ top: 0, behavior: "smooth" });
}

function limpiarFormulario() {
    document.getElementById("formRol").reset();
    document.getElementById("rol_id_editar").value   = "";
    document.getElementById("formTitle").textContent = "➕ Nuevo Rol";
}

function abrirModal(id)  { rolIdEliminar = id; document.getElementById("modalEliminar").classList.add("active"); }
function cerrarModal()   { rolIdEliminar = null; document.getElementById("modalEliminar").classList.remove("active"); }

async function confirmarEliminar() {
    const id = rolIdEliminar;
    cerrarModal();
    try {
        const res  = await fetch(`${API}/roles/${id}`, { method: "DELETE" });
        const data = await res.json();
        if (res.ok) { mostrarMensaje(`✅ ${data.msg}`, "ok"); cargarRoles(); }
        else         { mostrarMensaje(`❌ ${data.detail}`, "error"); }
    } catch { mostrarMensaje("❌ Error al conectar con el servidor", "error"); }
}

function mostrarMensaje(texto, tipo) {
    const msg = document.getElementById("mensaje");
    msg.className = `mensaje ${tipo}`;
    msg.textContent = texto;
    setTimeout(() => { msg.className = "mensaje"; msg.textContent = ""; }, 3500);
}

cargarRoles();