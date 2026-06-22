from app.interfaces import IDAO
from app.database.mysql_connection import get_mysql_connection

class ContaDAO(IDAO):
    def create(self, data):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    INSERT INTO contas (
                        id_usuario,
                        nome_conta,
                        tipo_conta,
                        saldo_inicial,
                        saldo_atual,
                        moeda
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (
                    data["id_usuario"],
                    data["nome_conta"],
                    data["tipo_conta"],
                    data["saldo_inicial"],
                    data["saldo_atual"],
                    data.get("moeda", "BRL")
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
                    SELECT id_conta, id_usuario, nome_conta, tipo_conta,
                            saldo_inicial, saldo_atual, moeda, ativo, data_criacao
                    FROM contas
                    ORDER BY id_conta DESC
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
                    SELECT id_conta, id_usuario, nome_conta, tipo_conta,
                            saldo_inicial, saldo_atual, moeda, ativo, data_criacao
                    FROM contas
                    WHERE id_conta = %s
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
                    SELECT id_conta, id_usuario, nome_conta, tipo_conta,
                            saldo_inicial, saldo_atual, moeda, ativo, data_criacao
                    FROM contas
                    WHERE id_usuario = %s
                    ORDER BY nome_conta ASC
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
                    UPDATE contas
                    SET nome_conta = %s,
                        tipo_conta = %s,
                        saldo_inicial = %s,
                        saldo_atual = %s,
                        moeda = %s,
                        ativo = %s
                    WHERE id_conta = %s
                """
                cursor.execute(sql, (
                    data["nome_conta"],
                    data["tipo_conta"],
                    data["saldo_inicial"],
                    data["saldo_atual"],
                    data.get("moeda", "BRL"),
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
                    DELETE FROM contas
                    WHERE id_conta = %s
                """
                cursor.execute(sql, (entity_id,))
                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()
    def atualizar_saldo(self, id_conta, novo_saldo):
        connection = get_mysql_connection()
        try:
            with connection.cursor() as cursor:
                sql = """
                    UPDATE contas
                    SET saldo_atual = %s
                    WHERE id_conta = %s
                """
                cursor.execute(sql, (
                    novo_saldo,
                    id_conta
                ))

                connection.commit()
                return cursor.rowcount
        finally:
            connection.close()
