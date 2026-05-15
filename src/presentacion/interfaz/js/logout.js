document.addEventListener("DOMContentLoaded", () => {
  const btnSalir = document.getElementById("btnSalir");

  if (!btnSalir) return;

  btnSalir.addEventListener("click", () => {
    localStorage.removeItem("token");
    localStorage.removeItem("rol");
    localStorage.removeItem("usuario_id");
    localStorage.removeItem("nombre");
    window.location.replace("/paginas/login.html");
  });
});