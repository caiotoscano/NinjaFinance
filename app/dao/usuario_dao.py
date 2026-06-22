#Faz a comunicação direta/alterações com a tabela
from app.interfaces import IDAO
from app.database.mysql_connection import get_mysql_connection

class UsuarioDAO(IDAO):
    def create(self, data):
        connection = get_mysql_connection()

        try:
            with connection.cursor() as cursor:
                sql = """
                    INSERT INTO usuarios (nome, email, senha_hash)
                    VALUES (%s, %s, %s)
                """
                cursor.execute(sql, (
                    data["nome"],
                    data["email"],
                    data["senha_hash"]
                ))
                connection.commit()
                return cursor.lastrowid
        finally:
            connection.close()
    def find_all(self):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT id_usuario, nome, email, data_criacao, ultimo_login, ativo
                    FROM usuarios
                    ORDER BY id_usuario DESC
                """
                cursor.execute(sql)
                return cursor.fetchall()
        finally:
            connection.close()
    def find_by_id(self, entity_id):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT id_usuario, nome, email, data_criacao, ultimo_login, ativo
                    FROM usuarios
                    WHERE id_usuario = %s
                """
                cursor.execute(sql, (entity_id,))
                return cursor.fetchone()
        finally:
            connection.close()
    def find_by_email(self, email):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT id_usuario, nome, email, senha_hash, ativo
                    FROM usuarios
                    WHERE email = %s
                """
                cursor.execute(sql, (email,))
                return cursor.fetchone()
        finally:
            connection.close()

    def update(self, entity_id, data):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    UPDATE usuarios
                    SET nome = %s,
                        email = %s,
                        ativo = %s
                        WHERE id_usuario = %s
                """
                cursor.execute(sql, (
                    data["nome"],
                    data["email"],
                    data["ativo"],
                    entity_id
                ))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()
    def delete(self, entity_id):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    DELETE FROM usuarios
                    WHERE id_usuario = %s
                """
                cursor.execute(sql, (entity_id,))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()