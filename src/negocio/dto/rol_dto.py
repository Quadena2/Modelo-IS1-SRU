from typing import Optional

from pydantic import BaseModel


class CrearRolDTO(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class ActualizarRolDTO(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None

class RolResponseDTO(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None

    class Config:
        from_attributes = True