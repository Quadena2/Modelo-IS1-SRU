from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db
from src.datos.repositorio.rol_repositorio import RolRepositorio
from src.negocio.dto.rol_dto import CrearRolDTO, ActualizarRolDTO
from src.negocio.servicios.rol_servicio import RolServicio

router = APIRouter(prefix="/roles", tags=["Roles"])

def get_servicio(db: Session = Depends(get_db)) -> RolServicio:
    return RolServicio(RolRepositorio(db))

@router.get("/")
def listar_roles(servicio: RolServicio = Depends(get_servicio)):
    return servicio.obtener_todos_rol_servicio()

@router.get("/{rol_id}")
def obtener_rol_por_id_servicio(rol_id: int, servicio: RolServicio = Depends(get_servicio)):
    return servicio.obtener_rol_por_id_servicio(rol_id)

@router.post("/", status_code=201)
def crear_rol(datos: CrearRolDTO, servicio: RolServicio = Depends(get_servicio)):
    return servicio.crear_rol_servicio(datos)

@router.put("/{rol_id}")
def actualizar_rol(rol_id: int, datos: ActualizarRolDTO, servicio: RolServicio = Depends(get_servicio)):
    return servicio.actualizar_rol_servicio(rol_id, datos)

@router.delete("/{rol_id}")
def eliminar_rol(rol_id: int, servicio: RolServicio = Depends(get_servicio)):
    return servicio.eliminar_rol_servicio(rol_id)