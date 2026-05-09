from sqlalchemy import text
from sqlalchemy.orm import Session

from src.datos.modelos.rol_modelo import Rol


class RolRepositorio:

    def __init__(self, db: Session):
        self.db = db

    def obtener_todos_rol_repositorio(self):
        sql = text("SELECT id, nombre, descripcion FROM rol")
        return self.db.execute(sql).mappings().all()

    def obtener_por_id_rol_repositorio(self, rol_id: int):
        sql = text("""
            SELECT id, nombre, descripcion FROM rol 
            WHERE id = :id
        """)
        return self.db.execute(sql, {"id": rol_id}).mappings().first()

    def obtener_por_nombre_rol_repositorio(self, nombre: str):
        sql = text("""
            SELECT id, nombre, descripcion FROM rol 
            WHERE nombre = :nombre 
        """)
        return self.db.execute(sql, {"nombre": nombre}).mappings().first()

    def crear_rol_repositorio(self, nombre: str, descripcion: str = None):
        sql = text("""
            INSERT INTO rol (nombre, descripcion) 
            VALUES (:nombre, :descripcion) 
        """)
        self.db.execute(sql, {"nombre": nombre, "descripcion": descripcion})
        self.db.commit()
        return self.obtener_por_nombre_rol_repositorio(nombre)

    def actualizar_rol_repositorio(self, rol_id: int, datos: dict):
        campos = ", ".join([f"{k} = :{k}" for k in datos.keys()])
        sql = text(f"""
            UPDATE rol 
            SET {campos} 
            WHERE id = :id 
        """)
        datos["id"] = rol_id
        self.db.execute(sql, datos)
        self.db.commit()
        return self.obtener_por_id_rol_repositorio(rol_id)

    def eliminar_rol_repositorio(self, rol_id: int):
        sql = text("DELETE FROM rol WHERE id = :id")
        self.db.execute(sql, {"id": rol_id})
        self.db.commit()
        return {"msg": "Rol eliminado correctamente"}



