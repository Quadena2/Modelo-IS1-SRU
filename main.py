from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from src.compartidos.config.database import engine, Base
from src.datos.modelos.usuario_modelo import Usuario
from src.datos.modelos.rol_modelo import Rol
from src.datos.modelos.password_reset_modelo import PasswordReset

# importacion de rutas
from src.presentacion.rutas.auth_ruta import router as auth_router
from src.presentacion.rutas.perfil_rutas import router as perfil_router
from src.presentacion.rutas.rol_ruta import router as rol_router
from src.presentacion.rutas.admin_ruta import router as admin_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema IS1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(perfil_router, prefix="/api")
app.include_router(rol_router, prefix="/api")
app.include_router(admin_router, prefix="/api")

app.mount("/paginas", StaticFiles(directory="src/presentacion/interfaz/paginas"), name="paginas")
app.mount("/css", StaticFiles(directory="src/presentacion/interfaz/css"), name="css")
app.mount("/js", StaticFiles(directory="src/presentacion/interfaz/js"), name="js")