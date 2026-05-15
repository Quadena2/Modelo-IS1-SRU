from sqlalchemy import text
from sqlalchemy.orm import Session


class PasswordResetRepositorio:
    def __init__(self, db: Session):
        self.db = db

    def crear_token_repositorio(self, usuario_id: int, token: str, fecha_expiracion):
        sql = text("""
            INSERT INTO password_reset (usuario_id, token, fecha_expiracion, usado) 
            VALUES (:usuario_id, :token, :fecha_expiracion, 0)
        """)
        self.db.execute(sql, {
            'usuario_id': usuario_id,
            'token': token,
            'fecha_expiracion': fecha_expiracion,
        })
        self.db.commit()

    def obtener_por_token_repositorio(self, token: str):
        sql = text("""
            SELECT id, usuario_id, token, fecha_expiracion, usado 
            FROM password_reset 
            WHERE token = :token 
        """)
        return self.db.execute(sql, {
            "token": token
        }).fetchone()

    def marcar_usado_token_repositorio(self, token: str):
        sql = text("""
            UPDATE password_reset SET usado = 1 
            WHERE token = :token 
        """)
        self.db.execute(sql, {"token": token})
        self.db.commit()

    def eliminar_token_usuario_repositorio(self, usuario_id: int):
        sql = text("""
            DELETE FROM password_reset WHERE usuario_id = :usuario_id
         """)
        self.db.execute(sql, {"usuario_id": usuario_id})
        self.db.commit()