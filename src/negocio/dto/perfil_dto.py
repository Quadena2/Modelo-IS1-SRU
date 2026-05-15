from typing import Optional

from pydantic import BaseModel


# Ver perfil (Respuesta del servidor)
class PerfilRespuestaUsuarioDTO(BaseModel):
    id: int
    nombre: str
    apPaterno: str
    apMaterno: str
    email: str
    celular: str
    rol: str
    estado: int

# Lo que se enviara en el formulario
class EditarPerfilUsuarioDTO(BaseModel):
    nombre: Optional[str] = None
    apPaterno: Optional[str] = None
    apMaterno: Optional[str] = None
    celular: Optional[str] = None