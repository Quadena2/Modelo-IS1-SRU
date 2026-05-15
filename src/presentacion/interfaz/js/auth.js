


function obtenerRol(){
    return localStorage.getItem("rol");
}

function protegerPagina(rolesPermitidos){
    const rol = obtenerRol();

    if (!rol){
        window.location.href="/paginas/login.html";
        return;
    }

    if (!rolesPermitidos.includes(rol)){
        window.location.href="/paginas/perfil.html"
    }
}