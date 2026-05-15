function protegerAdmin() {
  const token = localStorage.getItem("token");
  const rol = (localStorage.getItem("rol") || "").toLowerCase();
  const nombre = localStorage.getItem("nombre") || "Administrador";

  if (!token) {
    window.location.href = "/paginas/login.html";
    return false;
  }

  if (rol !== "admin") {
    window.location.href = "/paginas/perfil.html";
    return false;
  }

  document.getElementById("nombreUsuario").textContent = nombre;
  document.getElementById("rolUsuario").textContent = `Rol: ${rol}`;
  return true;
}

async function cargarResumenYUsuarios() {
  const token = localStorage.getItem("token");

  try {
    const [resResumen, resUsuarios] = await Promise.all([
      fetch("http://127.0.0.1:8000/api/admin/resumen", {
        headers: { Authorization: `Bearer ${token}` }
      }),
      fetch("http://127.0.0.1:8000/api/admin/usuarios", {
        headers: { Authorization: `Bearer ${token}` }
      })
    ]);

    const resumen = await resResumen.json();
    const usuarios = await resUsuarios.json();

    if (!resResumen.ok) throw new Error(resumen.detail || "Error al cargar resumen");
    if (!resUsuarios.ok) throw new Error(usuarios.detail || "Error al cargar usuarios");

    document.getElementById("totalUsuarios").textContent = resumen.estadisticas.usuarios ?? usuarios.length;
    document.getElementById("totalActivos").textContent = resumen.estadisticas.activos ?? 0;
    document.getElementById("totalInactivos").textContent = resumen.estadisticas.inactivos ?? 0;
    document.getElementById("totalRoles").textContent = [...new Set(usuarios.map(u => u.rol_nombre))].length;

    const tbody = document.getElementById("tablaUsuarios");
    tbody.innerHTML = usuarios.map(u => `
      <tr class="border-b last:border-0 hover:bg-slate-50">
        <td class="py-3 pr-4">${u.id}</td>
        <td class="py-3 pr-4">${u.nombre} ${u.apPaterno || ""} ${u.apMaterno || ""}</td>
        <td class="py-3 pr-4">${u.email}</td>
        <td class="py-3 pr-4">${u.rol_nombre || "-"}</td>
        <td class="py-3 pr-4">
          <span class="inline-flex rounded-full px-2 py-1 text-xs font-semibold ${u.estado === 1 ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"}">
            ${u.estado === 1 ? "Activo" : "Inactivo"}
          </span>
        </td>
      </tr>
    `).join("");

  } catch (error) {
    console.error(error);
  }
}

document.addEventListener("DOMContentLoaded", async () => {
  if (!protegerAdmin()) return;

  await cargarResumenYUsuarios();

  const btnCerrarSesion = document.getElementById("btnCerrarSesion");
  btnCerrarSesion.addEventListener("click", () => {
    localStorage.clear();
    window.location.href = "/paginas/login.html";
  });
});