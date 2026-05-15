from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.datos.repositorio import UsuarioRepositorio
from src.negocio.dto import PerfilRespuestaUsuarioDTO, EditarPerfilUsuarioDTO


class PerfilServicio:
    def __init__(self, db: Session):
        self.repo = UsuarioRepositorio(db)

    def obtener_perfil(self, usuario_id: int) -> PerfilRespuestaUsuarioDTO:
        usuario = self.repo.obtener_por_id_usuario_repositorio(usuario_id)

        if not usuario:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        return PerfilRespuestaUsuarioDTO(
            id = usuario.id,
            nombre=usuario.nombre,
            apPaterno=usuario.apPaterno,
            apMaterno=usuario.apMaterno,
            email=usuario.email,
            celular=usuario.celular,
            rol=usuario.rol,
            estado=usuario.estado,
        )

    def editar_perfil(self, usuario_id: int, datos: EditarPerfilUsuarioDTO) -> dict:
        usuario = self.repo.obtener_por_id_usuario_repositorio(usuario_id)

        if not usuario:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        data = datos.model_dump(exclude_unset=True)

        if not data:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No se enviaron datos para actualizar")

        self.repo.actualizar_usuario_repositorio(usuario_id=usuario_id, **data)

        return {"mensaje": "Perfil actualizado correctamente"}