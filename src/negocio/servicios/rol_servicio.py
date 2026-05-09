from fastapi import HTTPException

from src.datos.repositorio.rol_repositorio import RolRepositorio
from src.negocio.dto.rol_dto import ActualizarRolDTO, CrearRolDTO


class RolServicio:

    def __init__(self, repo: RolRepositorio):
        self.repo = repo

    def obtener_todos_rol_servicio(self):
        return self.repo.obtener_todos_rol_repositorio()

    def obtener_rol_por_id_servicio(self, rol_id: int):
        rol = self.repo.obtener_por_id_rol_repositorio(rol_id)
        if not rol:
            raise HTTPException(status_code=404, detail="Rol no encontrado")
        return rol

    def crear_rol_servicio(self, datos: CrearRolDTO):
        if self.repo.obtener_por_nombre_rol_repositorio(datos.nombre):
            raise HTTPException(status_code=400, detail="Rol ya existe")
        return self.repo.crear_rol_repositorio(datos.nombre, datos.descripcion)

    def actualizar_rol_servicio(self, rol_id: int, datos: ActualizarRolDTO):
        self.obtener_rol_por_id_servicio(rol_id)
        campos = datos.model_dump(exclude_none=True)
        if not campos:
            raise HTTPException(status_code=400, detail="No hay datos para actualizar")
        return self.repo.actualizar_rol_repositorio(rol_id, campos)

    def eliminar_rol_servicio(self, rol_id: int):
        self.obtener_rol_por_id_servicio(rol_id)
        return self.repo.eliminar_rol_repositorio(rol_id)