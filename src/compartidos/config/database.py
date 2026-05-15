from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# cargando las variables de entorno (.env)
load_dotenv()

# modelo base de configuración
class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASSWORD: str
    DB_DATABASE: str
    DEBUG: bool = False

    # Mailtrap
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str
    MAIL_PORT: int = 587
    MAIL_SERVER: str
    MAIL_STARTTLS: bool
    MAIL_SSL_TLS: bool
    FRONTEND_URL: str

    # token
    SECRET_KEY: str
    ALGORITHM: str
    TOKEN_EXPIRE_MINUTES: int = 15

    # construccion de la conexion SQLAlchemy (dialect+driver://usuario:password@host:puerto/nombre_db)
    # dialect = tipo de DB
    # driver = libreria para la conexion fisica
    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_DATABASE}"
        )

    # guia para Pydantic a encontrar las variables de entorno (.env)
    class Config:
        env_file = ".env"

# creacion de una sola instancia de condfiguracion para todo el proyecto
settings = Settings()

# conexion con la db, compartido por todo el proyecto
# echo=True (imprime en consola cada SQL ejecutado) - cambiar a False en Produccion
engine = create_engine(settings.database_url, echo=settings.DEBUG)

# manejo de sesiones, cada llamada genera una nueva sesion e independiente
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# case vacia que heredan los modelos (registrar tablas y ejecutarlas)
class Base(DeclarativeBase):
    pass

# dependencia de fastAPI (usar en los endpoint's)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()