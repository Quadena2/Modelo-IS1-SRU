import os
import secrets
from datetime import datetime, timezone, timedelta

import bcrypt
import jwt
from dotenv import load_dotenv
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.datos.repositorio import UsuarioRepositorio, PasswordResetRepositorio
from src.negocio.dto import (
    RegistroUsuarioDTO,
    LoginUsuarioDTO,
    TokenRespuestaLoginUsuarioDTO,
    RecuperarPasswordUsuarioDTO,
    ReestablecerPasswordUsuarioDTO
)

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))


class AuthServicio:
    def __init__(self, db: Session):
        self.usuario_repo = UsuarioRepositorio(db)
        self.password_repo = PasswordResetRepositorio(db)

    def registrarUsuarioServicio(self, datos: RegistroUsuarioDTO) -> dict:
        if self.usuario_repo.email_existe_usuario_repositorio(datos.email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El email ya se encuentra registrado")

        password_hash = bcrypt.hashpw(datos.password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        self.usuario_repo.crear_usuario_repositorio(
            nombre=datos.nombre,
            apPaterno=datos.apPaterno,
            apMaterno=datos.apMaterno,
            email=datos.email,
            password=password_hash,
            celular=datos.celular,
            rol_id=datos.rol_id
        )
        return {"mensaje": "Usuario registrado correctamente"}

    def loginUsuarioServicio(self, datos: LoginUsuarioDTO) -> TokenRespuestaLoginUsuarioDTO:
        usuario = self.usuario_repo.obtener_por_email_usuario_repositorio(datos.email)

        if not usuario:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales incorrectas")

        password_valido = bcrypt.checkpw(
            datos.password.encode("utf-8"),
            usuario["password"].encode("utf-8")
        )

        if not password_valido:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales incorrectas")

        if usuario["estado"] != 1:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Usuario inactivo")

        rol = usuario["rol"]

        token = self._generar_token(usuario["id"], rol)

        return TokenRespuestaLoginUsuarioDTO(
            token_acceso=token,
            rol=rol.lower().strip(),
            usuario_id=usuario["id"],
            nombre=usuario["nombre"]
        )

    def recuperar_password(self, datos: RecuperarPasswordUsuarioDTO) -> dict:
        usuario = self.usuario_repo.obtener_por_email_usuario_repositorio(datos.email)
        if not usuario:
            return {"mensaje": "Si el email existe recibiras un correo"}

        self.password_repo.eliminar_token_usuario_repositorio(usuario.id)

        token = secrets.token_urlsafe(32)
        fecha_expiracion = datetime.now(timezone.utc) + timedelta(hours=1)

        self.password_repo.crear_token_repositorio(
            usuario_id=usuario.id,
            token=token,
            fecha_expiracion=fecha_expiracion,
        )

        return {"mensaje": "Si el email existe, recibiras un correo", "token": token}

    def reestrablecer_password(self, datos: ReestablecerPasswordUsuarioDTO) -> dict:
        reset = self.password_repo.obtener_por_token_repositorio(datos.token)

        if not reset:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Token invalido")

        if reset.usado:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El token ya fue utilizado")

        expiracion = reset.fecha_expiracion
        if expiracion.tzinfo is None:
            expiracion = expiracion.replace(tzinfo=timezone.utc)

        if datetime.now(timezone.utc) > expiracion:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El token ha expirado")

        nueva_password_hash = bcrypt.hashpw(
            datos.nueva_password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        self.usuario_repo.actualizar_usuario_repositorio(
            usuario_id=reset.usuario_id,
            password=nueva_password_hash
        )

        self.password_repo.marcar_usado_token_repositorio(datos.token)

        return {"mensaje": "Contraseña actualizada correctamente"}

    def _generar_token(self, usuario_id: int, rol: str) -> str:
        payload = {
            "sub": str(usuario_id),
            "rol": rol,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        }
        return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)