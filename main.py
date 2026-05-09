from contextlib import asynccontextmanager
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import FileResponse, RedirectResponse
from starlette.staticfiles import StaticFiles


#   ----    DB  ----
from src.compartidos.config.database import engine, Base


#   -----   Importacion de Ruts
from src.presentacion.rutas.usuario_ruta import router as usuario_ruta
from src.presentacion.rutas.rol_ruta import router as rol_ruta


#   ------- Importacion de Modelos ---
from src.datos.modelos.usuario_modelo import Usuario
from src.datos.modelos.rol_modelo import Rol

#   ------- fin de Importacion de Modelos


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="Sistema de Reportes",
    version="1.0.0",
    description="API REST para gestion de usuarios con roles",
    lifespan=lifespan
)

# CORS, permite que el html se comunique con la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # en produccion cambiar al dominio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# auntar a la carpta html
app.mount("/interfaz", StaticFiles(directory="src/presentacion/interfaz"), name="interfaz")

# registrar ruta
app.include_router(usuario_ruta, prefix="/api")
app.include_router(rol_ruta, prefix="/api")

@app.get("/")
def root():
    return RedirectResponse(url="/interfaz/paginas/index.html")


