from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db
from src.datos.repositorio import UsuarioRepositorio
from src.compartidos.seguridad.dependencias import solo_roles_permitidos

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("")
def panel_admin(usuario_actual=Depends(solo_roles_permitidos(["admin"])), db: Session=Depends(get_db)):
    return {
        "mensaje": "Bienvenido al panel de administracion",
        "usuario": usuario_actual
    }

@router.get("/resumen")
def resumen_admin(
        usuario_actual=Depends(solo_roles_permitidos(["admin"])),
        db: Session=Depends(get_db)
):
    repo = UsuarioRepositorio(db)
    usuarios=repo.obtener_todos_usuarios_repositorio()

    total_usuario=len(usuarios)
    total_activos=sum(1 for u in usuarios if u.estado == 1)
    total_inactivos=sum(1 for u in usuarios if u.estado == 0)

    return {
        "mensaje": "Resumen administrativo",
        "estadisticas": {
            "usuarios": total_usuario,
            "activos": total_activos,
            "inactivos": total_inactivos
        }
    }

@router.get("/usuarios")
def listar_usuarios_admin(usuario=Depends(solo_roles_permitidos(["admin"])), db: Session=Depends(get_db)):
    repo=UsuarioRepositorio(db)
    usuarios=repo.obtener_todos_usuarios_repositorio()

    return [
        {
            "id": u["id"],
            "nombre": u["nombre"],
            "apPaterno": u["apPaterno"],
            "apMaterno": u["apMaterno"],
            "email": u["email"],
            "celular": u["celular"],
            "rol_id": u["rol_id"],
            "estado": u["estado"],
            "rol_nombre": u["rol_nombre"]
        }
        for u in usuarios
    ]