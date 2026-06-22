#Faz a comunicação direta/alterações com a tabela
from app.interfaces import IDAO
from app.database.mysql_connection import get_mysql_connection

class CategoriaDAO(IDAO):
    def create(self, data):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    INSERT INTO categorias (id_usuario, nome_categoria, tipo, cor, icone)
                    VALUES (%s, %s, %s, %s, %s)
                """

                cursor.execute(sql, (
                    data["id_usuario"],
                    data["nome_categoria"],
                    data["tipo"],
                    data["cor"],
                    data["icone"],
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
                    SELECT id_categoria, id_usuario, nome_categoria, tipo, cor, icone, ativa
                    FROM categorias
                    ORDER BY id_categoria DESC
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
                    SELECT id_categoria, id_usuario, nome_categoria, tipo, cor, icone, ativa
                    FROM categorias
                    WHERE id_categoria = %s
                """
                cursor.execute(sql, (entity_id,))
                return cursor.fetchone()
        finally:
            connection.close()
    def find_by_usuario(self, id_usuario):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    SELECT id_categoria, id_usuario, nome_categoria, tipo, cor, icone, ativa
                    FROM categorias
                    WHERE id_usuario = %s
                    ORDER BY nome_categoria ASC
                """
                cursor.execute(sql, (id_usuario,))
                return cursor.fetchall()
        finally:
            connection.close()

    def update(self, entity_id, data):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    UPDATE categorias
                    SET nome_categoria = %s,
                        tipo = %s,
                        cor = %s,
                        icone = %s,
                        ativa = %s
                        WHERE id_categoria = %s
                """
                cursor.execute(sql, (
                    data["nome_categoria"],
                    data["tipo"],
                    data.get("cor"),
                    data.get("icone"),
                    data["ativa"],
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
                    DELETE FROM categorias
                    WHERE id_categoria = %s
                """
                cursor.execute(sql, (entity_id,))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()
