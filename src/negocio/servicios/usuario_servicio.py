import bcrypt
from fastapi import HTTPException

from src.datos.repositorio.usuario_repositorio import UsuarioRepositorio
from src.negocio.dto.usuario_dto import CrearUsuarioDTO, ActualizarUsuarioDTO



class UsuarioServicio:
    def __init__(self, repo: UsuarioRepositorio):
        self.repo = repo

    @staticmethod
    def hashear_password(password: str) -> str:
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

    @staticmethod
    def verificar_password(plain: str, hashed: str) -> bool:
        return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))

    def obtener_todos_usuarios_servicio(self):
        return self.repo.obtener_todos_usuarios_repositorio()

    def obtener_usuario_por_id_servicio(self, usuario_id: int):
        usuario = self.repo.obtener_por_id_usuario_repositorio(usuario_id)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return usuario

    def obtener_usuario_por_email_servicio(self, usuario_email: str):
        usuario = self.repo.obtener_por_email_usuario_repositorio(usuario_email)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return usuario

    def crear_usuario_servicio(self, datos: CrearUsuarioDTO):
        print(">>> apPaterno recibido:", datos.apPaterno)
        if self.repo.obtener_por_email_usuario_repositorio(datos.email):
            raise HTTPException(status_code=400, detail="El email ya se encuentra registrado")
        password_hash = self.hashear_password(datos.password)
        return self.repo.crear_usuario_repositorio(datos.nombre, datos.apPaterno, datos.email, password_hash, datos.rol_id)

    def actualizar_usuario_servicio(self, usuario_id: int, datos: ActualizarUsuarioDTO):
        self.obtener_usuario_por_id_servicio(usuario_id)
        campos = datos.model_dump(exclude_none=True)
        if not campos:
            raise HTTPException(status_code=400, detail="No hay datos para actualizar")
        if "password" in campos:
            campos["password"] = self.hashear_password(campos["password"])
        return self.repo.actualizar_usuario_repositorio(usuario_id, campos)

    def cambiar_estado_usuario_servicio(self, usuario_id: int):
        usuario = self.obtener_usuario_por_id_servicio(usuario_id)
        nuevo_estado = 0 if usuario["estado"] == 1 else 1    # invierte el estado actual (1/0)
        return self.repo.cambiar_estado_usuario_repositorio(usuario_id, nuevo_estado)