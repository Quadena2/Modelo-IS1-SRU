from sqlalchemy import text
from sqlalchemy.orm import Session
from sqlalchemy.engine import CursorResult
from typing import cast


class UsuarioRepositorio:

    def __init__(self, db: Session):
        self.db = db


    def crear_usuario_repositorio(self, nombre: str, apPaterno: str, apMaterno: str, email: str, password: str, celular: str, rol_id: int):
        sql = text("""
            INSERT INTO usuario (nombre, apPaterno, apMaterno, email, password, celular, rol_id, estado) 
            VALUES (:nombre, :apPaterno, :apMaterno, :email, :password, :celular, :rol_id, :estado)
        """)
        self.db.execute(sql, {
            "nombre": nombre,
            "apPaterno": apPaterno,
            "apMaterno": apMaterno,
            "email": email,
            "password": password,
            "celular": celular,
            "rol_id": rol_id,
            "estado": 1
        })
        self.db.commit()
        # return self.obtener_por_email_usuario_repositorio(email)

    def obtener_todos_usuarios_repositorio(self):
        sql = text("""
            SELECT u.id, u.nombre, u.apPaterno, u.apMaterno, u.email, u.celular, u.rol_id, u.estado, r.nombre AS rol_nombre 
            FROM usuario u 
            INNER JOIN rol r ON u.rol_id = r.id
        """)
        return self.db.execute(sql).mappings().all()

    def obtener_por_id_usuario_repositorio(self, usuario_id: int):
        sql = text("""
            SELECT u.id, u.nombre, u.apPaterno, u.apMaterno, u.email, u.celular, u.rol_id, u.estado, r.nombre AS rol 
            FROM usuario u 
            INNER JOIN rol r ON u.rol_id = r.id
            WHERE u.id = :usuario_id
        """)
        return self.db.execute(sql, {"usuario_id": usuario_id}).mappings().fetchone()

    def obtener_por_email_usuario_repositorio(self, email: str):
        sql = text("""
                   SELECT u.id, u.nombre, u.apPaterno, u.apMaterno, u.email, u.password, u.celular, u.rol_id, u.estado, r.nombre AS rol  
                   FROM usuario u
                   INNER JOIN rol r ON u.rol_id = r.id
                   WHERE u.email = :email
                """)
        return self.db.execute(sql, {"email": email}).mappings().fetchone()


    def actualizar_usuario_repositorio(
            self,
            usuario_id: int,
            **campos
    ):
        campos={k: v for k, v in campos.items() if v is not None}

        if not campos:
            return 0

        set_sql = ", ".join([f"{campo} = :{campo}" for campo in campos.keys()])
        campos["id"]= usuario_id

        sql = text(f"UPDATE usuario SET {set_sql} WHERE id = :id")
        resultado = self.db.execute(sql, campos)
        self.db.commit()
        return resultado.rowcount
        # return self.obtener_por_id_usuario_repositorio(usuario_id)

    # ojo con el soft-delete incompleto
    def cambiar_estado_usuario_repositorio(self, usuario_id: int, estado: int):
        sql = text("""
            UPDATE usuario 
            SET estado = :estado
            WHERE id = :id 
        """)
        self.db.execute(sql, {"estado":estado, "id": usuario_id})
        self.db.commit()
        return self.obtener_por_id_usuario_repositorio(usuario_id)

    def email_existe_usuario_repositorio(self, email: str) -> bool:
        sql = text("""
            SELECT COUNT(*) AS total FROM usuario WHERE email = :email 
        """)
        resultado = self.db.execute(sql, {"email": email}).mappings().fetchone()
        return resultado["total"] > 0