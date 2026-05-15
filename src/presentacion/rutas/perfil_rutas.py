from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db
from src.negocio.dto import EditarPerfilUsuarioDTO
from src.negocio.servicios import PerfilServicio
from src.compartidos.seguridad.dependencias import get_usuario_actual

router = APIRouter(prefix="/perfil", tags=["Perfil"])

@router.get("")
def obtener_perfil(
        usuario_actual=Depends(get_usuario_actual),
        db: Session=Depends(get_db)
):
    servicio=PerfilServicio(db)
    return servicio.obtener_perfil(usuario_actual["usuario_id"])

@router.put("")
def editar_perfil(
        datos: EditarPerfilUsuarioDTO,
        usuario_actual=Depends(get_usuario_actual),
        db: Session=Depends(get_db)
):
    servicio=PerfilServicio(db)
    return servicio.editar_perfil(usuario_actual["usuario_id"], datos)
