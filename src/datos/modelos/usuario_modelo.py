from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from src.compartidos.config.database import Base


class Usuario(Base):
    __tablename__ = 'usuario'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(255), nullable=False)
    apPaterno = Column(String(255), nullable=False)
    apMaterno = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    rol_id = Column(Integer, ForeignKey("rol.id", ondelete="RESTRICT"), nullable=False)
    celular =Column(String(255))
    estado = Column(Integer, nullable=False, default=1)

rol = relationship("Rol", backref="usuario")