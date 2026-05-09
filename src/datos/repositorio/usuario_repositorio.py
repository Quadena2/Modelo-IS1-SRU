from sqlalchemy import text
from sqlalchemy.orm import Session


class UsuarioRepositorio:

    def __init__(self, db: Session):
        self.db = db

    def obtener_todos_usuarios_repositorio(self):
        sql = text("""
            SELECT u.id, u.nombre, u.apPaterno, u.email, u.rol_id, u.estado, r.nombre AS rol_nombre 
            FROM usuario u 
            INNER JOIN rol r ON u.rol_id = r.id
        """)
        return self.db.execute(sql).mappings().all()

    def obtener_por_id_usuario_repositorio(self, usuario_id: int):
        sql = text("""
            SELECT u.id, u.nombre, u.apPaterno, u.email, u.rol_id, u.estado, r.nombre AS rol_nombre 
            FROM usuario u 
            INNER JOIN rol r ON u.rol_id = r.id
            WHERE u.id = :id
        """)
        return self.db.execute(sql, {"id": usuario_id}).mappings().first()

    def obtener_por_email_usuario_repositorio(self, email: str):
        sql = text("""
                   SELECT u.id, u.nombre, u.apPaterno, u.email, u.password, u.rol_id, u.estado 
                   FROM usuario u
                   WHERE u.email = :email
                """)
        return self.db.execute(sql, {"email": email}).mappings().first()

    def crear_usuario_repositorio(self, nombre: str, apPaterno: str, email: str, password_hash: str, rol_id: int):
        sql = text("""
            INSERT INTO usuario (nombre, apPaterno, email, password, rol_id, estado) 
            VALUES (:nombre, :apPaterno, :email, :password, :rol_id, :estado)
        """)
        self.db.execute(sql, {
            "nombre": nombre,
            "apPaterno": apPaterno,
            "email": email,
            "password": password_hash,
            "rol_id": rol_id,
            "estado": 1
        })
        self.db.commit()
        return self.obtener_por_email_usuario_repositorio(email)

    def actualizar_usuario_repositorio(self, usuario_id: int, datos: dict):
        campos = ", ".join([f"{k} = :{k}" for k in datos.keys()])
        sql = text(f"""
            UPDATE usuario 
            SET {campos} 
            WHERE id = :id
        """)
        datos["id"] = usuario_id
        self.db.execute(sql, datos)
        self.db.commit()
        return self.obtener_por_id_usuario_repositorio(usuario_id)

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