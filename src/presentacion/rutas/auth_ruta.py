import os

from dotenv import load_dotenv
from fastapi import APIRouter, BackgroundTasks
from fastapi.params import Depends
from fastapi_mail import ConnectionConfig, MessageSchema, FastMail
from sqlalchemy.orm import Session

from src.compartidos.config.database import get_db
from src.negocio.dto import RegistroUsuarioDTO, LoginUsuarioDTO, RecuperarPasswordUsuarioDTO, \
    ReestablecerPasswordUsuarioDTO
from src.negocio.servicios import AuthServicio
from src.compartidos.config.mail import conf

router = APIRouter(prefix="/auth", tags=["Autenticacion"])

@router.post("/registro")
def registro(datos: RegistroUsuarioDTO, db: Session = Depends(get_db)):
    servicio = AuthServicio(db)
    return servicio.registrarUsuarioServicio(datos)

@router.post("/login")
def login(datos: LoginUsuarioDTO, db: Session = Depends(get_db)):
    servicio = AuthServicio(db)
    return servicio.loginUsuarioServicio(datos)

# !pendiente!!!!!!!!!!!!
@router.post("/recuperar")
async def recuperar_password(
        datos: RecuperarPasswordUsuarioDTO,
        background_tasks: BackgroundTasks,
        db: Session = Depends(get_db)
):
    servicio =AuthServicio(db)
    resultado=servicio.recuperar_password(datos)

    if "token" in resultado:
        enlace=f"http://127.0.0.1:8000/paginas/resetear.html?token={resultado['token']}"
        mensaje=MessageSchema(
            subject="Recuperacion de contraseña",
            recipients=[datos.email],
            body=f"""
            <div style="font-family: Arial, sans-serif; background:#f4f7fb; padding:30px;">
              <div style="max-width:600px; margin:0 auto; background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 4px 16px rgba(0,0,0,.08);">
                <div style="background:#1e3a5f; color:#fff; padding:24px; text-align:center;">
                  <h2 style="margin:0;">Recuperación de contraseña</h2>
                </div>
                <div style="padding:28px; color:#333; line-height:1.6;">
                  <p>Hemos recibido una solicitud para restablecer tu contraseña.</p>
                  <p>Haz clic en el botón para continuar:</p>
                  <div style="text-align:center; margin:30px 0;">
                    <a href="{enlace}" style="display:inline-block; background:#1e3a5f; color:#fff; text-decoration:none; padding:12px 24px; border-radius:8px; font-weight:bold;">
                      Restablecer contraseña
                    </a>
                  </div>
                  <p style="font-size:14px; color:#666;">Si el botón no funciona, copia y pega este enlace en tu navegador:</p>
                  <p style="word-break:break-all; font-size:14px; color:#1e3a5f;">{enlace}</p>
                  <p style="font-size:12px; color:#888; margin-top:24px;">Este enlace expira en 1 hora.</p>
                </div>
              </div>
            </div>
            """,
            subtype="html"
        )
        fm=FastMail(conf)
        background_tasks.add_task(fm.send_message, mensaje)

    return {"mensaje": resultado["mensaje"]}

@router.post("/resetear")
def resetear_password(datos: ReestablecerPasswordUsuarioDTO, db: Session = Depends(get_db)):
    servicio=AuthServicio(db)
    return servicio.reestrablecer_password(datos)