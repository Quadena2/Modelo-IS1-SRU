from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db
from src.datos.repositorio.usuario_repositorio import UsuarioRepositorio
from src.negocio.dto.usuario_dto import CrearUsuarioDTO, ActualizarUsuarioDTO
from src.negocio.servicios.usuario_servicio import UsuarioServicio

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

def get_servicio(db: Session = Depends(get_db)) -> UsuarioServicio:
    return UsuarioServicio(UsuarioRepositorio(db))

@router.get("/")
def listar_usuarios(servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.obtener_todos_usuarios_servicio()

@router.get("/email/{email}")
def obtener_por_email_usuario(email: str, servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.obtener_usuario_por_email_servicio(email)

@router.get("/{usuario_id}")
def obtener_por_id_usuario(usuario_id: int, servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.obtener_usuario_por_id_servicio(usuario_id)

@router.post("/", status_code=201)
def crear_usuario(datos: CrearUsuarioDTO, servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.crear_usuario_servicio(datos)

@router.put("/{usuario_id}")
def actualizar_usuario(usuario_id: int, datos: ActualizarUsuarioDTO, servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.actualizar_usuario_servicio(usuario_id, datos)

@router.patch("/{usuario_id}/cambiar-estado")
def cambiar_estado_usuario(usuario_id: int, servicio: UsuarioServicio = Depends(get_servicio)):
    return servicio.cambiar_estado_usuario_servicio(usuario_id)