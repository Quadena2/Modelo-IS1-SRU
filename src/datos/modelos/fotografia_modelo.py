from datetime import datetime, timezone

from sqlalchemy import Column, Integer, ForeignKey, String, DateTime

from src.compartidos.config.database import Base


class Fotografia(Base):
    __tablename__ = 'fotografia'

    id = Column(Integer, primary_key=True, index=True)
    reporte_id = Column(Integer, ForeignKey("reporte.id", onupdate="CASCADE"), nullable=False)
    imagen_url = Column(String(255), nullable=False)
    fecha_subida = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)