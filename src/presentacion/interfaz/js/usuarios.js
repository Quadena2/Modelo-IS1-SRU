const API = "http://127.0.0.1:8000/api";
let usuarioIdEliminar = null;

async function cargarUsuarios() {
    const tbody = document.getElementById("tablaUsuarios");
    tbody.innerHTML = `<tr><td colspan="7" class="table-empty">Cargando...</td></tr>`;
    try {
        const res  = await fetch(`${API}/usuarios/`);
        const data = await res.json();
        renderTabla(data);
    } catch {
        tbody.innerHTML = `<tr><td colspan="7" class="table-empty">❌ Error al cargar usuarios</td></tr>`;
    }
}

async function buscarUsuario() {
    const q     = document.getElementById("busqueda").value.trim();
    const tbody = document.getElementById("tablaUsuarios");
    if (!q) { cargarUsuarios(); return; }
    tbody.innerHTML = `<tr><td colspan="7" class="table-empty">Buscando...</td></tr>`;
    try {
        const res  = await fetch(`${API}/usuarios/${encodeURIComponent(q)}`);
        const data = await res.json();
        renderTabla(res.ok ? (Array.isArray(data) ? data : [data]) : []);
    } catch {
        tbody.innerHTML = `<tr><td colspan="7" class="table-empty">❌ Error al buscar</td></tr>`;
    }
}

function renderTabla(data) {
    const tbody = document.getElementById("tablaUsuarios");
    if (!data.length) {
        tbody.innerHTML = `<tr><td colspan="7" class="table-empty">No hay usuarios registrados</td></tr>`;
        return;
    }
    tbody.innerHTML = data.map(u => `
        <tr>
            <td class="mono">#${u.id}</td>
            <td>${u.nombre}</td>
            <td>${u.apPaterno}</td>
            <td>${u.email}</td>
            <td>${u.rol_nombre ?? u.rol_id}</td>
            <td class="estado-col">
                <span class="badge ${u.estado === 1 ? 'badge-active' : 'badge-inactive'}">
                    ${u.estado === 1 ? 'Activo' : 'Inactivo'}
                </span>
            </td>
            <td>
                <div class="actions-col">
                    <button class="btn btn-warning btn-sm" onclick="toggleEstado(${u.id}, ${u.estado})">
                        ${u.estado === 1 ? '🔴 Desactivar' : '🟢 Activar'}
                    </button>
                    <button class="btn btn-danger btn-sm" onclick="abrirModal(${u.id})">
                        🗑️ Eliminar
                    </button>
                </div>
            </td>
        </tr>
    `).join("");
}

async function toggleEstado(id, estadoActual) {
    try {
        const res  = await fetch(`${API}/usuarios/${id}/cambiar-estado`, { method: "PATCH" });
        const data = await res.json();
        if (res.ok) {
            mostrarMensaje(`✅ Usuario ${estadoActual === 1 ? "desactivado" : "activado"} correctamente`, "ok");
            cargarUsuarios();
        } else {
            mostrarMensaje(`❌ ${data.detail}`, "error");
        }
    } catch(err) {
        console.error("Error toggle:", err);
        mostrarMensaje("❌ Error al conectar con el servidor", "error");
    }
}

function abrirModal(id)  { usuarioIdEliminar = id; document.getElementById("modalEliminar").classList.add("active"); }
function cerrarModal()   { usuarioIdEliminar = null; document.getElementById("modalEliminar").classList.remove("active"); }

async function confirmarEliminar() {
    const id = usuarioIdEliminar;
    cerrarModal();
    try {
        const res  = await fetch(`${API}/usuarios/${id}`, { method: "DELETE" });
        const data = await res.json();
        if (res.ok) { mostrarMensaje(`✅ ${data.msg}`, "ok"); cargarUsuarios(); }
        else         { mostrarMensaje(`❌ ${data.detail}`, "error"); }
    } catch { mostrarMensaje("❌ Error al conectar con el servidor", "error"); }
}

function mostrarMensaje(texto, tipo) {
    const msg = document.getElementById("mensaje");
    msg.className = `mensaje ${tipo}`;
    msg.textContent = texto;
    setTimeout(() => { msg.className = "mensaje"; msg.textContent = ""; }, 3500);
}

cargarUsuarios();