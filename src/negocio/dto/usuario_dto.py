from typing import Optional

from pydantic import BaseModel, EmailStr


class CrearUsuarioDTO(BaseModel):
    nombre: str
    apPaterno: str
    email: EmailStr
    password: str
    rol_id: int

class ActualizarUsuarioDTO(BaseModel):
    nombre: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    rol_id: Optional[int] = None
    estado: Optional[int] = None

class UsuarioResponseDTO(BaseModel):
    id: int
    nombre: str
    apPaterno: str
    email: str
    rol_id: int
    estado: int
    rol_nombre: Optional[str] = None

    class Config:
        from_attributes =  True