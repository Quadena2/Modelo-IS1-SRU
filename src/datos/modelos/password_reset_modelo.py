from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean

from src.compartidos.config.database import Base


class PasswordReset(Base):
    __tablename__ = 'password_reset'

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuario.id", onupdate="CASCADE"), nullable=False)
    token = Column(String(255), nullable=False, unique=True)
    fecha_expiracion = Column(DateTime, nullable=False)
    usado = Column(Boolean, default=False)