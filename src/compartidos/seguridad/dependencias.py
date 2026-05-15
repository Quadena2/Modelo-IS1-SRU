import os

import jwt
from fastapi import Depends, HTTPException, status, security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db

bearer_scheme = HTTPBearer()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

# def get_usuario_actual(
#         credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
#         db: Session = Depends(get_db)
# ):
#     token = credentials.credentials
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         usuario_id = int(payload.get("sub"))
#         rol = payload.get("rol")
#         return {"usuario_id": usuario_id, "rol": rol}
#     except jwt.ExpiredSignatureError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expirado")
#     except jwt.InvalidTokenError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalido")

def get_usuario_actual(
        creds: HTTPAuthorizationCredentials=Depends(bearer_scheme)
):
    try:
        payload = jwt.decode(creds.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return {
            "usuario_id": int(payload["sub"]),
            "rol": payload.get("rol")
        }
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token invalido")

def solo_roles_permitidos(roles_permitidos: list[str]):

    def verificador(usuario_actual=Depends(get_usuario_actual)):
        rol=(usuario_actual.get("rol") or "").lower()
        permitidos=[r.lower() for r in roles_permitidos]

        if rol not in permitidos:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tienes permisos para acceder")
        return usuario_actual
    return verificador

# def solo_admin(usuario=Depends(get_usuario_actual)):
#     if usuario["rol"] != "admin":
#         raise HTTPException(
#             status_code=status.HTTP_403_FORBIDDEN, detail="Acceso solo para administradores"
#         )
#     return usuario