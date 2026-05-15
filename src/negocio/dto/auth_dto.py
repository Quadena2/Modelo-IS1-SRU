from pydantic import BaseModel, EmailStr, field_validator


class RegistroUsuarioDTO(BaseModel):
    nombre: str
    apPaterno: str
    apMaterno: str
    email: EmailStr
    password: str
    celular: str
    rol_id: int

    @field_validator("nombre", "apPaterno", "apMaterno")
    @classmethod
    def no_vacio(cls, value):
        if not value or not value.strip():
            raise ValueError("Este campo no puede estar vacio")
        return value.strip()

    @field_validator("password")
    @classmethod
    def password_segura(cls, value):
        if len(value) < 6:
            raise ValueError("La contraseña debe tener como minimo 6 caracteres")
        return value


class LoginUsuarioDTO(BaseModel):
    email: EmailStr
    password: str


class TokenRespuestaLoginUsuarioDTO(BaseModel):
    token_acceso: str
    token_tipo: str = "bearer"
    rol: str
    usuario_id: int
    nombre: str


class RecuperarPasswordUsuarioDTO(BaseModel):
    email: EmailStr


class ReestablecerPasswordUsuarioDTO(BaseModel):
    token: str
    nueva_password: str
    confirmar_password: str

    @field_validator("confirmar_password")
    @classmethod
    def password_conicide(cls, v: str, info) -> str:
        if "nueva_password" in info.data and v != info.data["nueva_password"]:
            raise ValueError("Las contraseñas no coinciden")
        return v